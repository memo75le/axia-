-- Canonical AXIA platform registry. All platforms start as planned.
INSERT INTO axia.platform_catalog (code, name, description, lifecycle_status) VALUES
('MP01', 'AXIA Finance', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned'),
('MP02', 'AXIA Assurance', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned'),
('MP03', 'AXIA Santé', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned'),
('MP04', 'AXIA Science', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned'),
('MP05', 'AXIA Éducation', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned'),
('MP06', 'AXIA Territoire', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned'),
('MP07', 'AXIA Tech', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned'),
('MP08', 'AXIA Intelligence', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned'),
('MP09', 'AXIA Connect', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned'),
('MP10', 'AXIA Industrie', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned'),
('MP11', 'AXIA Énergie', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned'),
('MP12', 'AXIA Défense', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned'),
('MP13', 'AXIA Planète', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned'),
('MP14', 'AXIA Mobilité', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned'),
('MP15', 'AXIA Média', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned'),
('MP16', 'AXIA Commerce', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned'),
('MP17', 'AXIA État', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned'),
('MP18', 'AXIA Social', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned'),
('MP19', 'AXIA Loisirs', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned'),
('MP20', 'AXIA Exploration', 'Fiche de cadrage initiale ; fonctions et disponibilité à valider.', 'planned')
ON CONFLICT (code) DO UPDATE SET name=EXCLUDED.name, description=EXCLUDED.description, updated_at=NOW();
