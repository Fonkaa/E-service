import fs from 'fs';
import path from 'path';
import PDFDocument from 'pdfkit';
import QRCode from 'qrcode';
import { prisma } from '../../lib/prisma.js';
import { env } from '../../config/env.js';

function ensureDir(dir) {
  if (!fs.existsSync(dir)) fs.mkdirSync(dir, { recursive: true });
}

export async function generateIssuedDocument({
  application,
  documentType,
  title,
  lines = [],
  issuingOfficerId,
  metadata = {},
}) {
  ensureDir(env.generatedDir);
  const referenceNumber = application.referenceNumber;
  const verifyUrl = `${env.appPublicUrl}/verify/${encodeURIComponent(referenceNumber)}`;
  const qrDataUrl = await QRCode.toDataURL(verifyUrl);
  const filename = `${referenceNumber.replaceAll('-', '_')}.pdf`;
  const pdfPath = path.join(env.generatedDir, filename);

  await new Promise((resolve, reject) => {
    const doc = new PDFDocument({ margin: 50 });
    const stream = fs.createWriteStream(pdfPath);
    doc.pipe(stream);

    doc.fontSize(18).text('Adama City E-Government Service Platform', { align: 'center' });
    doc.moveDown(0.5);
    doc.fontSize(10).fillColor('#666').text('ACADEMIC PROTOTYPE — SAMPLE DOCUMENT (NOT OFFICIAL)', {
      align: 'center',
    });
    doc.fillColor('#000');
    doc.moveDown();
    doc.fontSize(16).text(title, { align: 'center' });
    doc.moveDown();
    doc.fontSize(12).text(`Document type: ${documentType}`);
    doc.text(`Reference: ${referenceNumber}`);
    doc.text(`Issue date: ${new Date().toISOString().slice(0, 10)}`);
    doc.moveDown();
    lines.forEach((line) => doc.text(line));
    doc.moveDown();
    doc.fontSize(10).fillColor('#444').text(
      'This document was generated for academic demonstration only. Fees, procedures, and records are sample data.',
      { align: 'left' },
    );

    const qrBase64 = qrDataUrl.replace(/^data:image\/png;base64,/, '');
    const qrBuffer = Buffer.from(qrBase64, 'base64');
    doc.image(qrBuffer, doc.page.width - 150, doc.page.height - 180, { width: 100 });
    doc.fontSize(8).fillColor('#666').text('Scan to verify', doc.page.width - 150, doc.page.height - 70, {
      width: 100,
      align: 'center',
    });

    doc.end();
    stream.on('finish', resolve);
    stream.on('error', reject);
  });

  return prisma.issuedDocument.upsert({
    where: { applicationId: application.id },
    create: {
      applicationId: application.id,
      documentType,
      referenceNumber,
      pdfPath,
      qrPayload: verifyUrl,
      issuingOfficerId: issuingOfficerId || null,
      metadata,
    },
    update: {
      documentType,
      pdfPath,
      qrPayload: verifyUrl,
      issuingOfficerId: issuingOfficerId || null,
      metadata,
      issueDate: new Date(),
    },
  });
}

export async function verifyDocumentByReference(referenceNumber) {
  const issued = await prisma.issuedDocument.findUnique({
    where: { referenceNumber },
    include: {
      application: {
        include: {
          service: true,
          applicant: { select: { fullName: true } },
        },
      },
    },
  });
  if (!issued) return null;
  return {
    valid: true,
    referenceNumber: issued.referenceNumber,
    documentType: issued.documentType,
    issueDate: issued.issueDate,
    holderName: issued.application.applicant.fullName,
    serviceName: issued.application.service.name,
    note: 'Prototype verification result using sample data only.',
  };
}
