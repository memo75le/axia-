# API AXIA — 100 000 chemins annoncés
Répartition source: 55 420 internes, 44 580 externes. Ce dossier définit le registre; il ne génère pas 100 000 routes fictives.
Champs par chemin: ID source, méthode, path exact, système propriétaire, plateforme consommatrice, visibilité, version, auth/scopes, quotas, schémas request/response, erreurs, idempotence, audit, données personnelles, statut, tests et preuve.
Étapes: importer source; dédupliquer méthode+path+version; mapper vers 00–55, U-ARCH et MP01–MP20; comparer aux 31 routes FastAPI annoncées; distinguer code réel, prototype et idée; valider auth/sécurité/tests avant publication.
