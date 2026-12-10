# 🌡️ LST and UHI Analysis – ArcGIS Pro Python Toolbox

### GIS Automation | Remote Sensing | Thermal Analysis | Python

**Developed by:** Sudip Adhikary  
**Field:** MSc Geoinformatics | GIS and Remote Sensing  
**Platform:** ArcGIS Pro  
**Programming Language:** Python  
**Geospatial Library:** ArcPy and ArcGIS Spatial Analyst

---

## 1. Project Overview

This project presents a custom ArcGIS Pro Python Toolbox for automated Land Surface Temperature (LST) and Urban Heat Island (UHI) analysis using Landsat satellite imagery.

The toolbox integrates raster preprocessing, spectral calculations, vegetation analysis, emissivity estimation, thermal analysis and urban heat-related indices into a single geoprocessing workflow.

### Project Preview – Toolbox Interface

<p align="center">
  <img src="screenshots/01_toolbox_interface.png" width="900" alt="LST UHI ArcGIS Pro Python Toolbox Interface">
</p>

---

## 2. Objectives

- Automate LST processing using ArcGIS Pro.
- Calculate spectral radiance and brightness temperature.
- Derive NDVI, vegetation proportion and emissivity.
- Estimate LST using thermal bands.
- Calculate Average LST, UHI, SUHI and UFTVI.
- Generate multiple raster outputs within one workflow.

---

## 3. Software and Technologies

| Technology | Application |
|---|---|
| ArcGIS Pro | GIS processing and visualization |
| Python | Toolbox development |
| ArcPy | Geoprocessing automation |
| Spatial Analyst | Raster analysis |
| Landsat imagery | Thermal and multispectral data |
| Raster Calculator | Spectral and thermal calculations |

---

## 4. Input Parameters

The toolbox accepts the following input parameters:

- Study Area Polygon
- Landsat Band 4
- Landsat Band 5
- Landsat Band 10
- Landsat Band 11
- Radiance Multiplicative and Additive Factors
- Thermal K1 and K2 Constants

### Toolbox Parameter Interface

<p align="center">
  <img src="screenshots/02_toolbox_outputs.png" width="900" alt="ArcGIS Pro LST UHI Toolbox Parameters and Outputs">
</p>

---

## 5. Processing Workflow

The toolbox automates the following processing steps:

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

### Methodology Workflow

<p align="center">
  <img src="screenshots/03_processing_workflow.png" width="950" alt="LST and UHI Processing Workflow">
</p>

---

## 6. Generated Outputs

The toolbox generates 15 raster outputs.

| Category | Generated Raster Outputs |
|---|---|
| Radiance | Radiance B4, B5, B10, B11 |
| Brightness Temperature | BT B10, BT B11 |
| Vegetation | NDVI, Pv |
| Emissivity | Emissivity |
| Land Surface Temperature | LST B10, LST B11, Average LST |
| Urban Heat Indices | UHI, SUHI, UFTVI |

### Generated Output Interface

<p align="center">
  <img src="screenshots/02_toolbox_outputs.png" width="900" alt="Generated LST UHI Raster Outputs">
</p>

---

## 7. Output Maps and Visualization

The following section presents the spatial outputs generated through the toolbox.

### 7.1 Average Land Surface Temperature (LST)

<p align="center">
  <img src="[outputs/maps/AVG_LST.png](https://github.com/sudip-gis/LST-UHI-Analysis/blob/main/outputs/maps/AVG_LST.jpg)" width="900" alt="Average Land Surface Temperature Map">
</p>

### 7.2 Urban Heat Island (UHI)

<p align="center">
  <img src="outputs/maps/UHI.png" width="900" alt="Urban Heat Island Map">
</p>

### 7.3 Surface Urban Heat Island (SUHI)

<p align="center">
  <img src="outputs/maps/SUHI.png" width="900" alt="Surface Urban Heat Island Map">
</p>

### 7.4 Urban Thermal Field Variance Index (UFTVI)

<p align="center">
  <img src="outputs/maps/UFTVI.png" width="900" alt="Urban Thermal Field Variance Index Map">
</p>

---

## 8. Requirements

- ArcGIS Pro
- Python environment configured for ArcGIS Pro
- ArcPy
- Spatial Analyst extension licence
- Landsat satellite imagery
- Study area boundary polygon

---

## 9. Repository Structure

```text
LST-UHI-Analysis/
│
├── README.md
│
├── toolbox/
│   └── LST_UHI_Toolbox.pyt
│
├── screenshots/
│   ├── 01_toolbox_interface.png
│   ├── 02_toolbox_outputs.png
│   └── 03_processing_workflow.png
│
├── outputs/
│   ├── maps/
│   │   ├── Average_LST_Map.png
│   │   ├── UHI_Map.png
│   │   ├── SUHI_Map.png
│   │   └── UFTVI_Map.png
│   │
│   └── rasters/
│
└── documentation/
    └── Methodology.pdf

```

---

## 10. Author

**Sudip Adhikary**  
MSc Geoinformatics

**Technical Interests:** GIS Automation | Remote Sensing | Python | GeoAI | Spatial Analysis

**GitHub:** [sudip-gis](https://github.com/sudip-gis)

**LinkedIn:** [Sudip Adhikary](https://linkedin.com/in/sudip-adhikary-38445237a)

---

## Important Note

The toolbox provides an automated workflow for LST and UHI analysis. Sensor-specific equations, input calibration factors, units and index interpretation should be verified for the selected Landsat dataset before operational use.

*Developed as a GIS automation project using ArcGIS Pro Python Toolbox and ArcPy.*
