# Comparaison ? TP 6 (AutoML et d?ploiement)

| Critere | Manuel (TP 3) | H2O AutoML | FLAML |
| :--- | :--- | :--- | :--- |
| **F1 sur le jeu test** | 0.8669 | 0.8757 | 0.8359 |
| **Modele retenu** | foret 300 | Stacked Ensemble | LightGBM |
| **Latence mediane** | - | 450.0 ms | 4.1 ms |
| **Latence p95** | - | 470.8 ms | 21.8 ms |
| **Taille du modele** | 7.8 Mo | 4.7 Mo | 44 Ko |
| **Dependances en prod** | Python | Python + Java + serveur H2O | Python |
| **Explicabilite** | Moyenne (arbres) | Faible (ensemble) | Moyenne (LightGBM) |
