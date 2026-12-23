import { prisma } from '../lib/prisma.js';
import { generateIssuedDocument } from '../shared/documents/pdf.service.js';

export async function onApplicationApproved({ application, actor }) {
  const serviceCode = application.service?.code;
  const form = application.formData || {};

  switch (serviceCode) {
    case 'NEW_BUSINESS_REGISTRATION': {
      const year = new Date().getFullYear();
      const count = await prisma.businessRecord.count();
      const registrationNumber = `BRN-${year}-${String(count + 1).padStart(5, '0')}`;
      await prisma.businessRecord.upsert({
        where: { applicationId: application.id },
        create: {
          applicationId: application.id,
          businessName: form.businessName || 'Sample Business',
          businessType: form.businessType || 'General',
          ownerName: form.ownerFullName || application.applicant?.fullName || 'Owner',
          ownerNationalId: form.ownerNationalId || 'SAMPLE-ID',
          address: form.businessAddress || 'Adama, Ethiopia',
          contactPhone: form.contactPhone || null,
          contactEmail: form.contactEmail || null,
          registrationNumber,
        },
        update: {
          businessName: form.businessName || 'Sample Business',
          businessType: form.businessType || 'General',
          ownerName: form.ownerFullName || application.applicant?.fullName || 'Owner',
          address: form.businessAddress || 'Adama, Ethiopia',
        },
      });
      await generateIssuedDocument({
        application,
        documentType: 'BUSINESS_REGISTRATION_CERTIFICATE',
        title: 'Sample Business Registration Confirmation',
        issuingOfficerId: actor.id,
        lines: [
          `Business name: ${form.businessName || 'Sample Business'}`,
          `Business type: ${form.businessType || 'General'}`,
          `Owner: ${form.ownerFullName || 'Owner'}`,
          `Address: ${form.businessAddress || 'Adama, Ethiopia'}`,
          `Sample registration number: ${registrationNumber}`,
        ],
        metadata: { registrationNumber },
      });
      break;
    }
    case 'LAND_INFORMATION_REQUEST': {
      const parcel = await prisma.landParcel.findFirst({
        where: form.parcelId ? { parcelId: form.parcelId } : undefined,
      });
      const parcelInfo = parcel || {
        parcelId: form.parcelId || 'SAMPLE-PARCEL',
        locationDescription: 'Sample location in Adama',
        areaSqm: '500',
        ownershipName: 'Sample Owner',
        landUse: 'Residential',
      };
      await generateIssuedDocument({
        application,
        documentType: 'LAND_INFORMATION_RESPONSE',
        title: 'Sample Land Information Response',
        issuingOfficerId: actor.id,
        lines: [
          `Requested parcel ID: ${parcelInfo.parcelId}`,
          `Location: ${parcelInfo.locationDescription}`,
          `Area (sqm): ${parcelInfo.areaSqm}`,
          `Ownership name (sample): ${parcelInfo.ownershipName}`,
          `Land use: ${parcelInfo.landUse || 'N/A'}`,
          `Purpose of request: ${form.purpose || 'Information'}`,
        ],
        metadata: { parcelId: parcelInfo.parcelId },
      });
      break;
    }
    case 'JOB_SEEKER_REGISTRATION': {
      const year = new Date().getFullYear();
      const count = await prisma.jobSeekerProfile.count();
      const cardReference = `JSC-${year}-${String(count + 1).padStart(5, '0')}`;
      await prisma.jobSeekerProfile.upsert({
        where: { userId: application.applicantId },
        create: {
          applicationId: application.id,
          userId: application.applicantId,
          fullName: form.fullName || application.applicant?.fullName || 'Job Seeker',
          dateOfBirth: form.dateOfBirth ? new Date(form.dateOfBirth) : null,
          gender: form.gender || null,
          educationLevel: form.educationLevel || null,
          skills: form.skills || null,
          experienceSummary: form.experienceSummary || null,
          cardReference,
          cardIssuedAt: new Date(),
          cardExpiresAt: new Date(Date.now() + 365 * 24 * 60 * 60 * 1000),
          status: 'ACTIVE',
        },
        update: {
          applicationId: application.id,
          fullName: form.fullName || application.applicant?.fullName || 'Job Seeker',
          educationLevel: form.educationLevel || null,
          skills: form.skills || null,
          experienceSummary: form.experienceSummary || null,
          cardReference,
          cardIssuedAt: new Date(),
          status: 'ACTIVE',
        },
      });
      await generateIssuedDocument({
        application,
        documentType: 'JOB_SEEKER_CARD',
        title: 'Sample Job Seeker Registration Card',
        issuingOfficerId: actor.id,
        lines: [
          `Name: ${form.fullName || 'Job Seeker'}`,
          `Education: ${form.educationLevel || 'N/A'}`,
          `Skills: ${form.skills || 'N/A'}`,
          `Card reference: ${cardReference}`,
        ],
        metadata: { cardReference },
      });
      break;
    }
    case 'CERTIFICATE_REQUEST': {
      await generateIssuedDocument({
        application,
        documentType: form.certificateType || 'GENERAL_CERTIFICATE',
        title: `Sample ${form.certificateType || 'Certificate'}`,
        issuingOfficerId: actor.id,
        lines: [
          `Certificate type: ${form.certificateType || 'General Certificate'}`,
          `Holder: ${application.applicant?.fullName || 'Citizen'}`,
          `Purpose: ${form.purpose || 'Official use'}`,
        ],
        metadata: { certificateType: form.certificateType || 'GENERAL_CERTIFICATE' },
      });
      break;
    }
    default: {
      await generateIssuedDocument({
        application,
        documentType: 'SERVICE_CONFIRMATION',
        title: 'Sample Service Confirmation',
        issuingOfficerId: actor.id,
        lines: [
          `Service: ${application.service?.name || 'Service'}`,
          'This sample confirmation was issued by the prototype workflow.',
        ],
      });
    }
  }
}
