@echo off
chcp 65001 >nul
title Pipeline Apache Spark - Telecom Churn Big Data
cd /d "%~dp0"
echo =====================================================================
echo    LANCEMENT DU PIPELINE APACHE SPARK (Calcul Distribue Big Data)
echo =====================================================================
echo.
python src/pipeline_spark.py
echo.
pause
