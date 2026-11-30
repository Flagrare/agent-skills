CREATE TABLE stores (
  id BIGINT PRIMARY KEY,
  name VARCHAR(120) NOT NULL,
  -- 'item_menu': sells items managed on the item management page (/stores/:id/items)
  -- 'appointments': sells booked services, priced on the services page (/stores/:id/services)
  catalog_type VARCHAR(20) NOT NULL
);

CREATE TABLE pricing_requests (
  id BIGINT PRIMARY KEY,
  store_id BIGINT NOT NULL REFERENCES stores(id),
  created_at TIMESTAMP NOT NULL,
  status VARCHAR(20) NOT NULL
);
