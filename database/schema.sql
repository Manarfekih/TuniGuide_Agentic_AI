PRAGMA foreign_keys = ON;
CREATE TABLE IF NOT EXISTS heritage_sites (
 site_id INTEGER PRIMARY KEY, site_name TEXT NOT NULL UNIQUE,
 location TEXT NOT NULL, unesco_inscription_year INTEGER, short_description TEXT
);
CREATE TABLE IF NOT EXISTS visitor_statistics (
 statistic_id INTEGER PRIMARY KEY, site_id INTEGER NOT NULL, year INTEGER NOT NULL,
 visitor_count INTEGER NOT NULL CHECK(visitor_count >= 0),
 data_note TEXT NOT NULL DEFAULT 'SYNTHETIC DEMONSTRATION DATA',
 FOREIGN KEY(site_id) REFERENCES heritage_sites(site_id), UNIQUE(site_id, year)
);
CREATE TABLE IF NOT EXISTS cultural_events (
 event_id INTEGER PRIMARY KEY, site_id INTEGER NOT NULL, event_name TEXT NOT NULL,
 event_year INTEGER NOT NULL, event_type TEXT NOT NULL,
 FOREIGN KEY(site_id) REFERENCES heritage_sites(site_id)
);
