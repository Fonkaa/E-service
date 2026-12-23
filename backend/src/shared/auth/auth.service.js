import bcrypt from 'bcrypt';
import { prisma } from '../../lib/prisma.js';
import { writeAuditLog } from '../audit/audit.service.js';

const SALT_ROUNDS = 10;

export async function registerCitizen({ fullName, email, password, phone, ipAddress }) {
  const existing = await prisma.user.findUnique({ where: { email: email.toLowerCase() } });
  if (existing) {
    const err = new Error('Email is already registered');
    err.status = 409;
    throw err;
  }

  const passwordHash = await bcrypt.hash(password, SALT_ROUNDS);
  const user = await prisma.user.create({
    data: {
      fullName,
      email: email.toLowerCase(),
      passwordHash,
      phone: phone || null,
      role: 'CITIZEN',
    },
  });

  await writeAuditLog({
    actorId: user.id,
    actionType: 'USER_REGISTERED',
    targetType: 'User',
    targetId: user.id,
    ipAddress,
  });

  return sanitizeUser(user);
}

export async function authenticateUser({ email, password, ipAddress }) {
  const user = await prisma.user.findUnique({
    where: { email: email.toLowerCase() },
    include: { department: true },
  });

  if (!user) {
    const err = new Error('Invalid email or password');
    err.status = 401;
    throw err;
  }

  if (user.accountStatus === 'DISABLED') {
    const err = new Error('Account is disabled');
    err.status = 403;
    throw err;
  }

  if (user.accountStatus === 'LOCKED' && user.lockedUntil && user.lockedUntil > new Date()) {
    const err = new Error('Account is temporarily locked. Try again later or contact an administrator.');
    err.status = 403;
    throw err;
  }

  const ok = await bcrypt.compare(password, user.passwordHash);
  if (!ok) {
    const failedLogins = user.failedLogins + 1;
    const data = { failedLogins };
    if (failedLogins >= 5) {
      data.accountStatus = 'LOCKED';
      data.lockedUntil = new Date(Date.now() + 15 * 60 * 1000);
    }
    await prisma.user.update({ where: { id: user.id }, data });
    const err = new Error('Invalid email or password');
    err.status = 401;
    throw err;
  }

  const updated = await prisma.user.update({
    where: { id: user.id },
    data: {
      failedLogins: 0,
      lockedUntil: null,
      accountStatus: 'ACTIVE',
    },
    include: { department: true },
  });

  await writeAuditLog({
    actorId: user.id,
    actionType: 'USER_LOGIN',
    targetType: 'User',
    targetId: user.id,
    ipAddress,
  });

  return sanitizeUser(updated);
}

export async function updateProfile(userId, { fullName, phone }) {
  const user = await prisma.user.update({
    where: { id: userId },
    data: {
      ...(fullName !== undefined ? { fullName } : {}),
      ...(phone !== undefined ? { phone } : {}),
    },
    include: { department: true },
  });
  return sanitizeUser(user);
}

export function sanitizeUser(user) {
  return {
    id: user.id,
    fullName: user.fullName,
    email: user.email,
    phone: user.phone,
    role: user.role,
    accountStatus: user.accountStatus,
    departmentId: user.departmentId,
    department: user.department
      ? {
          id: user.department.id,
          name: user.department.name,
          code: user.department.code,
          moduleCode: user.department.moduleCode,
        }
      : null,
    createdAt: user.createdAt,
  };
}

export async function createUserByAdmin(data, actorId, ipAddress) {
  const passwordHash = await bcrypt.hash(data.password, SALT_ROUNDS);
  const user = await prisma.user.create({
    data: {
      fullName: data.fullName,
      email: data.email.toLowerCase(),
      passwordHash,
      phone: data.phone || null,
      role: data.role,
      departmentId: data.departmentId || null,
      accountStatus: data.accountStatus || 'ACTIVE',
    },
    include: { department: true },
  });

  await writeAuditLog({
    actorId,
    actionType: 'ADMIN_USER_CREATED',
    targetType: 'User',
    targetId: user.id,
    details: { role: user.role },
    ipAddress,
  });

  return sanitizeUser(user);
}
