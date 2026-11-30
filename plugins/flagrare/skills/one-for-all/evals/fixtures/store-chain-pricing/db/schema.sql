CREATE TABLE stores (
  id BIGINT PRIMARY KEY,
  chain_id BIGINT NOT NULL,
  name VARCHAR(120) NOT NULL
);

-- Items are imported from the chain's point-of-sale system.
CREATE TABLE items (
  id BIGINT PRIMARY KEY,
  store_id BIGINT NOT NULL REFERENCES stores(id),
  external_id VARCHAR(64) NOT NULL,
  name VARCHAR(120) NOT NULL,
  base_rate_cents BIGINT NOT NULL
);

CREATE TABLE item_prices (
  id BIGINT PRIMARY KEY,
  store_id BIGINT NOT NULL REFERENCES stores(id),
  external_id VARCHAR(64) NOT NULL,
  price_cents BIGINT NOT NULL
);

CREATE TRIGGER items_after_rate_update
AFTER UPDATE OF base_rate_cents ON items
FOR EACH ROW
BEGIN
  DELETE FROM item_prices WHERE external_id = NEW.external_id;
  INSERT INTO item_prices (store_id, external_id, price_cents)
    VALUES (NEW.store_id, NEW.external_id, NEW.base_rate_cents);
END;
