from sqlalchemy import text

from connection import get_engine


engine = get_engine()


query = """

CREATE TABLE IF NOT EXISTS business_data (
    data_id BIGSERIAL PRIMARY KEY,
    dataset_id INTEGER NOT NULL,
    company_id INTEGER NOT NULL,
    data_row JSONB NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_business_dataset
        FOREIGN KEY (dataset_id)
        REFERENCES datasets(dataset_id)
        ON DELETE CASCADE,

    CONSTRAINT fk_business_company
        FOREIGN KEY (company_id)
        REFERENCES companies(company_id)
        ON DELETE CASCADE
);

"""


with engine.begin() as connection:
    connection.execute(text(query))


print("Business data table created successfully!")