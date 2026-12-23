import bcrypt from 'bcrypt';
import { PrismaClient } from '@prisma/client';

const prisma = new PrismaClient();

async function upsertUser({
  email,
  fullName,
  password,
  role,
  phone,
  departmentId,
}) {
  const passwordHash = await bcrypt.hash(password, 10);
  return prisma.user.upsert({
    where: { email },
    update: {
      fullName,
      passwordHash,
      role,
      phone,
      departmentId,
      accountStatus: 'ACTIVE',
      failedLogins: 0,
      lockedUntil: null,
    },
    create: {
      email,
      fullName,
      passwordHash,
      role,
      phone,
      departmentId,
    },
  });
}

async function main() {
  console.log('Seeding Adama E-Gov prototype sample data...');

  const departments = [
    {
      code: 'BUSINESS_OFFICE',
      name: 'Business Registration and Licensing Office',
      moduleCode: 'BUSINESS',
      description: 'Proposed office label for Module 1 (to be verified).',
    },
    {
      code: 'LAND_OFFICE',
      name: 'Land Administration Office',
      moduleCode: 'LAND',
      description: 'Proposed office label for Module 2 (to be verified).',
    },
    {
      code: 'EMPLOYMENT_OFFICE',
      name: 'Employment and Job Seeker Services Office',
      moduleCode: 'EMPLOYMENT',
      description: 'Proposed office label for Module 3 (to be verified).',
    },
    {
      code: 'DOCUMENT_OFFICE',
      name: 'Document and Certificate Issuing Office',
      moduleCode: 'DOCUMENT',
      description: 'Proposed office label for Module 4 (to be verified).',
    },
  ];

  const deptMap = {};
  for (const d of departments) {
    deptMap[d.code] = await prisma.department.upsert({
      where: { code: d.code },
      update: d,
      create: d,
    });
  }

  const services = [
    {
      code: 'NEW_BUSINESS_REGISTRATION',
      name: 'New Business Registration',
      moduleCode: 'BUSINESS',
      departmentId: deptMap.BUSINESS_OFFICE.id,
      description:
        'Register a new business and receive a sample registration confirmation after officer review.',
      instructions:
        'Complete the form with business and owner details, upload sample supporting documents, submit, and complete the simulated fee payment if shown.',
      requiredDocuments: ['Owner ID copy (sample)', 'Passport-size photo (sample)', 'Proof of address (sample)'],
      sampleFee: 500,
      isPriorityService: true,
      formSchemaKey: 'new_business_registration',
    },
    {
      code: 'BUSINESS_LICENSE_APPLICATION',
      name: 'Business License Application',
      moduleCode: 'BUSINESS',
      departmentId: deptMap.BUSINESS_OFFICE.id,
      description: 'Apply for a sample business license linked to an existing registration.',
      instructions: 'Provide the sample business registration number and license details.',
      requiredDocuments: ['Business registration confirmation (sample)'],
      sampleFee: 750,
      formSchemaKey: 'business_license_application',
    },
    {
      code: 'BUSINESS_LICENSE_RENEWAL',
      name: 'Business License Renewal',
      moduleCode: 'BUSINESS',
      departmentId: deptMap.BUSINESS_OFFICE.id,
      description: 'Renew an existing sample business license.',
      instructions: 'Enter the current license reference and renewal details.',
      requiredDocuments: ['Current license copy (sample)'],
      sampleFee: 400,
      formSchemaKey: 'business_license_renewal',
    },
    {
      code: 'BUSINESS_LICENSE_AMENDMENT',
      name: 'Business License Amendment',
      moduleCode: 'BUSINESS',
      departmentId: deptMap.BUSINESS_OFFICE.id,
      description: 'Request amendment of selected fields on a sample license.',
      instructions: 'Describe the amendment and attach supporting sample documents.',
      requiredDocuments: ['Supporting amendment evidence (sample)'],
      sampleFee: 300,
      formSchemaKey: 'business_license_amendment',
    },
    {
      code: 'LAND_INFORMATION_REQUEST',
      name: 'Land Information Request',
      moduleCode: 'LAND',
      departmentId: deptMap.LAND_OFFICE.id,
      description: 'Request sample land parcel information. Does not change ownership records.',
      instructions: 'Enter a sample parcel ID from the prototype dataset and state the purpose of the request.',
      requiredDocuments: ['Requester ID copy (sample)'],
      sampleFee: 150,
      isPriorityService: true,
      formSchemaKey: 'land_information_request',
    },
    {
      code: 'LAND_REGISTRATION',
      name: 'Land Registration',
      moduleCode: 'LAND',
      departmentId: deptMap.LAND_OFFICE.id,
      description: 'Register a new sample land parcel record.',
      instructions: 'Provide parcel location, area, and ownership sample details.',
      requiredDocuments: ['Survey sketch (sample)', 'Ownership evidence (sample)'],
      sampleFee: 800,
      formSchemaKey: 'land_registration',
    },
    {
      code: 'LAND_OWNERSHIP_TRANSFER',
      name: 'Land Ownership Transfer',
      moduleCode: 'LAND',
      departmentId: deptMap.LAND_OFFICE.id,
      description: 'Request transfer of a sample land parcel ownership record.',
      instructions: 'Provide current and new owner sample details and parcel ID.',
      requiredDocuments: ['Transfer agreement (sample)', 'IDs of parties (sample)'],
      sampleFee: 1000,
      formSchemaKey: 'land_ownership_transfer',
    },
    {
      code: 'PROPERTY_DOCUMENT_REQUEST',
      name: 'Property Document Request',
      moduleCode: 'LAND',
      departmentId: deptMap.LAND_OFFICE.id,
      description: 'Request a sample property-related document for an existing parcel.',
      instructions: 'Select document type and parcel ID.',
      requiredDocuments: ['Requester ID copy (sample)'],
      sampleFee: 200,
      formSchemaKey: 'property_document_request',
    },
    {
      code: 'JOB_SEEKER_REGISTRATION',
      name: 'Job Seeker Registration',
      moduleCode: 'EMPLOYMENT',
      departmentId: deptMap.EMPLOYMENT_OFFICE.id,
      description: 'Register a job seeker profile for review and sample card reference issuance.',
      instructions: 'Provide personal, education, skills, and experience information.',
      requiredDocuments: ['ID copy (sample)', 'Education evidence (sample)'],
      sampleFee: 0,
      isPriorityService: true,
      formSchemaKey: 'job_seeker_registration',
    },
    {
      code: 'JOB_SEEKER_CARD_ISSUANCE',
      name: 'Job Seeker Card Issuance',
      moduleCode: 'EMPLOYMENT',
      departmentId: deptMap.EMPLOYMENT_OFFICE.id,
      description: 'Request issuance of a sample job seeker card for an approved profile.',
      instructions: 'Reference an approved job seeker registration.',
      requiredDocuments: ['Approved registration confirmation (sample)'],
      sampleFee: 100,
      formSchemaKey: 'job_seeker_card_issuance',
    },
    {
      code: 'JOB_SEEKER_CARD_RENEWAL',
      name: 'Job Seeker Card Renewal',
      moduleCode: 'EMPLOYMENT',
      departmentId: deptMap.EMPLOYMENT_OFFICE.id,
      description: 'Renew a sample job seeker card nearing expiry.',
      instructions: 'Provide the current card reference.',
      requiredDocuments: ['Current card copy (sample)'],
      sampleFee: 80,
      formSchemaKey: 'job_seeker_card_renewal',
    },
    {
      code: 'EMPLOYMENT_INFO_UPDATE',
      name: 'Employment Information Management',
      moduleCode: 'EMPLOYMENT',
      departmentId: deptMap.EMPLOYMENT_OFFICE.id,
      description: 'Request an update to employment information on a job seeker profile.',
      instructions: 'Describe the employment update and attach sample evidence.',
      requiredDocuments: ['Employment evidence (sample)'],
      sampleFee: 0,
      formSchemaKey: 'employment_info_update',
    },
    {
      code: 'CERTIFICATE_REQUEST',
      name: 'Certificate Request',
      moduleCode: 'DOCUMENT',
      departmentId: deptMap.DOCUMENT_OFFICE.id,
      description: 'Request a sample certificate with a verification reference and QR code.',
      instructions: 'Select certificate type, state purpose, and upload supporting sample documents.',
      requiredDocuments: ['Supporting evidence (sample)'],
      sampleFee: 120,
      isPriorityService: true,
      formSchemaKey: 'certificate_request',
    },
    {
      code: 'LOST_DOCUMENT_REPLACEMENT',
      name: 'Replacement of Lost Documents',
      moduleCode: 'DOCUMENT',
      departmentId: deptMap.DOCUMENT_OFFICE.id,
      description: 'Request replacement of a previously issued sample document.',
      instructions: 'Provide the original reference number and reason for replacement.',
      requiredDocuments: ['Police report or loss statement (sample)'],
      sampleFee: 150,
      formSchemaKey: 'lost_document_replacement',
    },
  ];

  for (const s of services) {
    await prisma.service.upsert({
      where: { code: s.code },
      update: s,
      create: s,
    });
  }

  await upsertUser({
    email: 'admin@adama-egov.local',
    fullName: 'System Administrator',
    password: 'Admin123!',
    role: 'ADMIN',
    phone: '+251900000001',
  });

  await upsertUser({
    email: 'citizen@adama-egov.local',
    fullName: 'Sample Citizen',
    password: 'Citizen123!',
    role: 'CITIZEN',
    phone: '+251900000002',
  });

  const citizen2 = await upsertUser({
    email: 'business.owner@adama-egov.local',
    fullName: 'Sample Business Owner',
    password: 'Citizen123!',
    role: 'CITIZEN',
    phone: '+251900000003',
  });

  await upsertUser({
    email: 'officer.business@adama-egov.local',
    fullName: 'Business Office Officer',
    password: 'Officer123!',
    role: 'OFFICER',
    phone: '+251900000011',
    departmentId: deptMap.BUSINESS_OFFICE.id,
  });
  await upsertUser({
    email: 'head.business@adama-egov.local',
    fullName: 'Business Department Head',
    password: 'Officer123!',
    role: 'DEPARTMENT_HEAD',
    phone: '+251900000012',
    departmentId: deptMap.BUSINESS_OFFICE.id,
  });

  await upsertUser({
    email: 'officer.land@adama-egov.local',
    fullName: 'Land Office Officer',
    password: 'Officer123!',
    role: 'OFFICER',
    phone: '+251900000021',
    departmentId: deptMap.LAND_OFFICE.id,
  });
  await upsertUser({
    email: 'head.land@adama-egov.local',
    fullName: 'Land Department Head',
    password: 'Officer123!',
    role: 'DEPARTMENT_HEAD',
    phone: '+251900000022',
    departmentId: deptMap.LAND_OFFICE.id,
  });

  await upsertUser({
    email: 'officer.employment@adama-egov.local',
    fullName: 'Employment Office Officer',
    password: 'Officer123!',
    role: 'OFFICER',
    phone: '+251900000031',
    departmentId: deptMap.EMPLOYMENT_OFFICE.id,
  });
  await upsertUser({
    email: 'head.employment@adama-egov.local',
    fullName: 'Employment Department Head',
    password: 'Officer123!',
    role: 'DEPARTMENT_HEAD',
    phone: '+251900000032',
    departmentId: deptMap.EMPLOYMENT_OFFICE.id,
  });

  await upsertUser({
    email: 'officer.document@adama-egov.local',
    fullName: 'Document Office Officer',
    password: 'Officer123!',
    role: 'OFFICER',
    phone: '+251900000041',
    departmentId: deptMap.DOCUMENT_OFFICE.id,
  });
  await upsertUser({
    email: 'head.document@adama-egov.local',
    fullName: 'Document Department Head',
    password: 'Officer123!',
    role: 'DEPARTMENT_HEAD',
    phone: '+251900000042',
    departmentId: deptMap.DOCUMENT_OFFICE.id,
  });

  const parcels = [
    {
      parcelId: 'ADM-PARCEL-001',
      locationDescription: 'Kebele 01, near main market, Adama (sample)',
      areaSqm: 450,
      ownershipName: 'Sample Owner One',
      landUse: 'Residential',
    },
    {
      parcelId: 'ADM-PARCEL-002',
      locationDescription: 'Industrial zone block B, Adama (sample)',
      areaSqm: 1200,
      ownershipName: 'Sample Owner Two',
      landUse: 'Commercial',
    },
    {
      parcelId: 'ADM-PARCEL-003',
      locationDescription: 'Kebele 08 residential area, Adama (sample)',
      areaSqm: 320,
      ownershipName: 'Sample Owner Three',
      landUse: 'Residential',
    },
  ];

  for (const p of parcels) {
    await prisma.landParcel.upsert({
      where: { parcelId: p.parcelId },
      update: p,
      create: p,
    });
  }

  const citizen = await prisma.user.findUnique({ where: { email: 'citizen@adama-egov.local' } });
  const obligations = [
    {
      userId: citizen.id,
      obligationType: 'Sample City Service Charge',
      description: 'Illustrative municipal service charge for demonstration only.',
      amountDue: 250,
      dueDate: new Date(Date.now() + 30 * 24 * 60 * 60 * 1000),
      status: 'UNPAID',
    },
    {
      userId: citizen2.id,
      obligationType: 'Sample Business Related Fee',
      description: 'Illustrative business-related sample obligation. Not an official tax assessment.',
      amountDue: 800,
      dueDate: new Date(Date.now() + 45 * 24 * 60 * 60 * 1000),
      status: 'UNPAID',
    },
  ];

  for (const o of obligations) {
    const existing = await prisma.taxObligation.findFirst({
      where: {
        userId: o.userId,
        obligationType: o.obligationType,
        status: 'UNPAID',
      },
    });
    if (!existing) {
      await prisma.taxObligation.create({ data: o });
    }
  }

  console.log('Seed complete.');
  console.log('Demo accounts (sample only):');
  console.log('  admin@adama-egov.local / Admin123!');
  console.log('  citizen@adama-egov.local / Citizen123!');
  console.log('  officer.business@adama-egov.local / Officer123!');
  console.log('  head.business@adama-egov.local / Officer123!');
}

main()
  .catch((e) => {
    console.error(e);
    process.exit(1);
  })
  .finally(async () => {
    await prisma.$disconnect();
  });
