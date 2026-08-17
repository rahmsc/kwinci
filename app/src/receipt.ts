/**
 * Receipt stub.
 *
 * After an Act turn, Kwinci shows what actually changed in the Set
 * instead of claiming work it cannot verify.
 */

export type ReceiptLine = {
  label: string;
  detail: string;
};

export function formatReceipt(lines: ReceiptLine[]): string {
  return lines.map((line) => `${line.label}: ${line.detail}`).join("\n");
}
