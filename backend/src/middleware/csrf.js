import Tokens from 'csrf';

const tokens = new Tokens();

export function ensureCsrfSecret(req, _res, next) {
  if (!req.session.csrfSecret) {
    req.session.csrfSecret = tokens.secretSync();
  }
  next();
}

export function csrfTokenHandler(req, res) {
  if (!req.session.csrfSecret) {
    req.session.csrfSecret = tokens.secretSync();
  }
  const token = tokens.create(req.session.csrfSecret);
  res.json({ csrfToken: token });
}

export function verifyCsrf(req, res, next) {
  if (['GET', 'HEAD', 'OPTIONS'].includes(req.method)) {
    return next();
  }

  // Allow unauthenticated auth endpoints to establish a session first via GET /csrf
  const token = req.get('x-csrf-token') || req.body?._csrf;
  const secret = req.session?.csrfSecret;

  if (!secret || !token || !tokens.verify(secret, token)) {
    return res.status(403).json({ error: 'Invalid CSRF token' });
  }
  next();
}
