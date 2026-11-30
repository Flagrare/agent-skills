import { db } from './db';

export async function renderPricingRequest(requestId: number) {
  const request = await db.one('SELECT id, store_id, status FROM pricing_requests WHERE id = ?', [requestId]);
  const store = await db.one('SELECT id, name FROM stores WHERE id = ?', [request.store_id]);
  return { title: `Pricing request #${request.id}`, store: store.name, status: request.status };
}
