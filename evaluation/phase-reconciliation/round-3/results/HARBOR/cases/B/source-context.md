# Partner order import

The service imports partner orders into the order ledger. Duplicate partner IDs must be idempotent. Invalid records need a rejection reason. Transient failures may retry up to three times. A privacy owner must approve data retention and access controls before implementation starts. Existing order API behavior must remain compatible.
