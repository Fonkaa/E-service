export function requireAuth(req, res, next) {
  if (!req.session?.userId) {
    return res.status(401).json({ error: 'Authentication required' });
  }
  next();
}

export function requireRoles(...roles) {
  return (req, res, next) => {
    if (!req.session?.userId) {
      return res.status(401).json({ error: 'Authentication required' });
    }
    if (!roles.includes(req.session.role)) {
      return res.status(403).json({ error: 'Insufficient permissions' });
    }
    next();
  };
}

export function attachSessionUser(req, _res, next) {
  req.user = req.session?.userId
    ? {
        id: req.session.userId,
        role: req.session.role,
        fullName: req.session.fullName,
        email: req.session.email,
        departmentId: req.session.departmentId || null,
      }
    : null;
  next();
}
