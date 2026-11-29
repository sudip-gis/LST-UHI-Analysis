# LST and UHI Analysis – ArcGIS Pro Python Toolbox

**Developed by:** Sudip Adhikary  
**Field:** MSc Geoinformatics | GIS and Remote Sensing  
**Platform:** ArcGIS Pro  
**Programming Language:** Python  
**Geospatial Library:** ArcPy and ArcGIS Spatial Analyst

## 1. Project Overview

This project presents a custom ArcGIS Pro Python Toolbox for automated Land Surface Temperature (LST) and Urban Heat Island (UHI) analysis using Landsat satellite imagery.

The toolbox integrates raster preprocessing, spectral calculations, vegetation analysis, emissivity estimation, thermal analysis and urban heat-related indices into a single geoprocessing workflow.

## 2. Objectives

- Automate LST processing using ArcGIS Pro.
- Calculate spectral radiance and brightness temperature.
- Derive NDVI, vegetation proportion and emissivity.
- Estimate LST using thermal bands.
- Calculate Average LST, UHI, SUHI and UFTVI.
- Generate multiple raster outputs within one workflow.

## 3. Software and Technologies

- ArcGIS Pro
- Python
- ArcPy
- ArcGIS Spatial Analyst
- Landsat Remote Sensing Data
- Raster Geoprocessing

## 4. Input Parameters

- Study Area Polygon
- Landsat Band 4
- Landsat Band 5
- Landsat Band 10
- Landsat Band 11
- Radiance Multiplicative and Additive Factors
- Thermal K1 and K2 Constants

## 5. Processing Workflow

1. Study-area masking using Extract by Mask.
2. Radiance calculation for Bands 4, 5, 10 and 11.
3. Brightness Temperature calculation for Bands 10 and 11.
4. NDVI calculation.
5. Proportion of Vegetation (Pv) calculation.
6. Emissivity estimation.
7. LST calculation for Bands 10 and 11.
8. Average LST calculation.
9. UHI calculation.
10. SUHI calculation.
11. UFTVI calculation.

## 6. Generated Outputs

The toolbox generates 15 raster outputs:

- Radiance B4, B5, B10 and B11
- Brightness Temperature B10 and B11
- NDVI
- Proportion of Vegetation (Pv)
- Emissivity
- LST B10 and B11
- Average LST
- UHI
- SUHI
- UFTVI

## 7. Toolbox Screenshots

Screenshots of the ArcGIS Pro geoprocessing interface, output parameters and generated maps are included in this repository.

## 8. Requirements

- ArcGIS Pro
- Python environment configured for ArcGIS Pro
- ArcPy
- Spatial Analyst extension licence

## 9. Author

**Sudip Adhikary**  
MSc Geoinformatics  
GIS | Remote Sensing | Python | Spatial Analysis

LinkedIn: https://linkedin.com/in/sudip-adhikary-38445237a

---

*Note: Sensor-specific equations, input calibration factors, units and index interpretation should be verified for the selected Landsat dataset before operational use.*
