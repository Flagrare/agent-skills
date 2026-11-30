import { db } from './db';

export async function listItems(storeId: number) {
  return db.query('SELECT id, name, base_rate_cents FROM items WHERE store_id = ?', [storeId]);
}

export async function getPrice(storeId: number, externalId: string) {
  return db.one('SELECT price_cents FROM item_prices WHERE store_id = ? AND external_id = ?', [storeId, externalId]);
}
