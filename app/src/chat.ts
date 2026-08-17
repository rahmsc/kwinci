/**
 * Chat surface stub.
 *
 * Learn: ask about the Set, craft, mixing, genres, sound design.
 * Act: request a supported change in producer language.
 *
 * Production UI is not in this snapshot.
 */

export type Mode = "learn" | "act";

export type ChatTurn = {
  mode: Mode;
  message: string;
};

export type Receipt = {
  summary: string;
  changed: string[];
};

export async function sendTurn(_turn: ChatTurn): Promise<Receipt> {
  throw new Error(
    "Snapshot only — the production agent and Live bridge are not published.",
  );
}
