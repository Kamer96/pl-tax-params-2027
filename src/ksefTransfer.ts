/**
 * pl-tax-params-2027 - KSeF Number Validator & Polish B2B / MPP Bank Transfer Title Formatter (2027)
 * License: MIT | Live documentation & calculators: https://dataradar24.com/dane/
 */

const KSEF_NUMBER_REGEX = /^\d{10}-\d{8}-[0-9A-F]{6}-[0-9A-F]{6}-[0-9A-F]{2}$/i;
const NIP_REGEX = /^\d{10}$/;

export interface TransferTitleOptions {
  ksefId: string;
  splitPayment?: boolean;
  vatPln?: number;
  buyerNip?: string;
  note?: string;
}

export function normalizeNip(raw: string): string {
  return String(raw || '').replace(/[\s-]/g, '').replace(/^PL/i, '');
}

export function validatePolishNip(raw: string): boolean {
  const nip = normalizeNip(raw);
  if (!NIP_REGEX.test(nip) || /^(\d)\1{9}$/.test(nip)) return false;
  const weights = [6, 5, 7, 2, 3, 4, 5, 6, 7];
  const sum = weights.reduce((acc, w, idx) => acc + w * Number(nip[idx]), 0);
  const check = sum % 11;
  return check !== 10 && check === Number(nip[9]);
}

export function validateKsefNumber(raw: string): boolean {
  const trimmed = String(raw || '').trim().toUpperCase();
  if (!KSEF_NUMBER_REGEX.test(trimmed)) return false;
  const sellerNip = trimmed.slice(0, 10);
  return validatePolishNip(sellerNip);
}

export function buildB2bTransferTitle(opts: TransferTitleOptions): string {
  const id = String(opts.ksefId || '').trim().toUpperCase();
  if (!KSEF_NUMBER_REGEX.test(id)) {
    throw new Error('Nieprawidlowy format numeru KSeF (oczekiwano NIP-YYYYMMDD-XXXXXX-XXXXXX-XX)');
  }
  const cleanNote = String(opts.note || '').replace(/[\/]/g, ' ').trim().slice(0, 33);

  if (opts.splitPayment) {
    const vat = Math.max(0, Number(opts.vatPln || 0)).toFixed(2).replace('.', ',');
    const nip = normalizeNip(opts.buyerNip || id.slice(0, 10));
    const txtPart = cleanNote ? `/TXT/${cleanNote}` : '';
    return `/VAT/${vat}/IDC/${nip}/INV/${id}${txtPart}`;
  }

  return cleanNote ? `/KSEF/${id}/${cleanNote}` : `/KSEF/${id}`;
}
