export function fieldsForService(formSchemaKey) {
  switch (formSchemaKey) {
    case 'new_business_registration':
      return [
        ['businessName', 'Business name'],
        ['businessType', 'Business type'],
        ['ownerFullName', 'Owner full name'],
        ['ownerNationalId', 'Owner national ID (sample)'],
        ['businessAddress', 'Business address'],
        ['contactPhone', 'Contact phone'],
        ['contactEmail', 'Contact email'],
      ];
    case 'land_information_request':
      return [
        ['parcelId', 'Parcel ID (sample)', 'text', 'Try ADM-PARCEL-001'],
        ['purpose', 'Purpose of request'],
        ['requesterContact', 'Requester contact details'],
      ];
    case 'job_seeker_registration':
      return [
        ['fullName', 'Full name'],
        ['dateOfBirth', 'Date of birth', 'date'],
        ['gender', 'Gender'],
        ['educationLevel', 'Education level'],
        ['skills', 'Skills'],
        ['experienceSummary', 'Work experience summary', 'textarea'],
        ['contactDetails', 'Contact details'],
      ];
    case 'certificate_request':
      return [
        ['certificateType', 'Certificate type'],
        ['purpose', 'Purpose'],
        ['additionalNotes', 'Additional notes', 'textarea'],
      ];
    case 'business_license_application':
      return [
        ['registrationNumber', 'Existing business registration number (sample)'],
        ['licenseCategory', 'License category'],
        ['businessAddress', 'Business address'],
      ];
    case 'business_license_renewal':
      return [
        ['licenseReference', 'Current license reference'],
        ['expiryDate', 'Current expiry date', 'date'],
      ];
    case 'business_license_amendment':
      return [
        ['licenseReference', 'License reference'],
        ['amendmentDetails', 'Amendment details', 'textarea'],
      ];
    case 'land_registration':
      return [
        ['locationDescription', 'Location description'],
        ['areaSqm', 'Area (sqm)'],
        ['ownershipName', 'Ownership name (sample)'],
        ['landUse', 'Land use'],
      ];
    case 'land_ownership_transfer':
      return [
        ['parcelId', 'Parcel ID'],
        ['currentOwner', 'Current owner (sample)'],
        ['newOwner', 'New owner (sample)'],
        ['transferReason', 'Transfer reason', 'textarea'],
      ];
    case 'property_document_request':
      return [
        ['parcelId', 'Parcel ID'],
        ['documentType', 'Property document type'],
      ];
    case 'job_seeker_card_issuance':
      return [
        ['profileReference', 'Approved job seeker reference'],
        ['deliveryPreference', 'Delivery preference'],
      ];
    case 'job_seeker_card_renewal':
      return [
        ['cardReference', 'Current card reference'],
        ['expiryDate', 'Current expiry date', 'date'],
      ];
    case 'employment_info_update':
      return [
        ['cardReference', 'Job seeker card/profile reference'],
        ['employmentUpdate', 'Employment update details', 'textarea'],
      ];
    case 'lost_document_replacement':
      return [
        ['originalReference', 'Original document reference'],
        ['lossReason', 'Reason for replacement', 'textarea'],
      ];
    default:
      return [
        ['details', 'Application details', 'textarea'],
        ['notes', 'Notes', 'textarea'],
      ];
  }
}
