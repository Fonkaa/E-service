import { Router } from 'express';
import { asyncHandler } from '../middleware/errorHandler.js';
import { verifyDocumentByReference } from '../shared/documents/pdf.service.js';

const router = Router();

router.get(
  '/:referenceNumber',
  asyncHandler(async (req, res) => {
    const result = await verifyDocumentByReference(req.params.referenceNumber);
    if (!result) {
      return res.status(404).json({
        valid: false,
        error: 'Not Found',
        message: 'No issued document matches this reference number.',
      });
    }
    res.json(result);
  }),
);

export default router;
