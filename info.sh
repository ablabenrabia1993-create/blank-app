#!/bin/bash

echo "TP Open Science"
echo "Production Animale"
echo "Nom: Benrebiaa Abla"
echo "Master 1 - Production Animale"
echo "Annee universitaire: 2026/2027"

echo "------------------------"
echo "Fichier de donnees:"
echo "animaux.csv"

echo "Nombre d'animaux:"
tail -n +2 animaux.csv | wc -l
