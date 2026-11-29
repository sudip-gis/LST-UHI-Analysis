# -*- coding: utf-8 -*-

import arcpy
from arcpy.sa import *


class Toolbox(object):

    def __init__(self):
        self.label = "LST and UHI Toolbox"
        self.alias = "lst_uhi"
        self.tools = [LST_UHI_Analysis]


class LST_UHI_Analysis(object):

    def __init__(self):
        self.label = "LST and UHI Analysis"
        self.description = (
            "LST and UHI workflow using separate radiance calculations "
            "for Bands 4, 5, 10 and 11."
        )
        self.canRunInBackground = False

    def getParameterInfo(self):

        # =========================================================
        # INPUTS
        # =========================================================

        study_area = arcpy.Parameter(
            displayName="Study Area",
            name="study_area",
            datatype="GPFeatureLayer",
            parameterType="Required",
            direction="Input"
        )

        band4 = arcpy.Parameter(
            displayName="Band 4",
            name="band4",
            datatype="GPRasterLayer",
            parameterType="Required",
            direction="Input"
        )

        band5 = arcpy.Parameter(
            displayName="Band 5",
            name="band5",
            datatype="GPRasterLayer",
            parameterType="Required",
            direction="Input"
        )

        band10 = arcpy.Parameter(
            displayName="Band 10",
            name="band10",
            datatype="GPRasterLayer",
            parameterType="Required",
            direction="Input"
        )

        band11 = arcpy.Parameter(
            displayName="Band 11",
            name="band11",
            datatype="GPRasterLayer",
            parameterType="Required",
            direction="Input"
        )

        # =========================================================
        # RADIANCE FACTORS
        # =========================================================

        m4 = arcpy.Parameter(
            displayName="Band 4 Multiplicative Factor",
            name="m4",
            datatype="GPDouble",
            parameterType="Required",
            direction="Input"
        )

        a4 = arcpy.Parameter(
            displayName="Band 4 Additive Factor",
            name="a4",
            datatype="GPDouble",
            parameterType="Required",
            direction="Input"
        )

        m5 = arcpy.Parameter(
            displayName="Band 5 Multiplicative Factor",
            name="m5",
            datatype="GPDouble",
            parameterType="Required",
            direction="Input"
        )

        a5 = arcpy.Parameter(
            displayName="Band 5 Additive Factor",
            name="a5",
            datatype="GPDouble",
            parameterType="Required",
            direction="Input"
        )

        m10 = arcpy.Parameter(
            displayName="Band 10 Multiplicative Factor",
            name="m10",
            datatype="GPDouble",
            parameterType="Required",
            direction="Input"
        )

        a10 = arcpy.Parameter(
            displayName="Band 10 Additive Factor",
            name="a10",
            datatype="GPDouble",
            parameterType="Required",
            direction="Input"
        )

        m11 = arcpy.Parameter(
            displayName="Band 11 Multiplicative Factor",
            name="m11",
            datatype="GPDouble",
            parameterType="Required",
            direction="Input"
        )

        a11 = arcpy.Parameter(
            displayName="Band 11 Additive Factor",
            name="a11",
            datatype="GPDouble",
            parameterType="Required",
            direction="Input"
        )

        # =========================================================
        # BRIGHTNESS TEMPERATURE CONSTANTS
        # =========================================================

        k1_10 = arcpy.Parameter(
            displayName="Band 10 K1 Constant",
            name="k1_10",
            datatype="GPDouble",
            parameterType="Required",
            direction="Input"
        )

        k2_10 = arcpy.Parameter(
            displayName="Band 10 K2 Constant",
            name="k2_10",
            datatype="GPDouble",
            parameterType="Required",
            direction="Input"
        )

        k1_11 = arcpy.Parameter(
            displayName="Band 11 K1 Constant",
            name="k1_11",
            datatype="GPDouble",
            parameterType="Required",
            direction="Input"
        )

        k2_11 = arcpy.Parameter(
            displayName="Band 11 K2 Constant",
            name="k2_11",
            datatype="GPDouble",
            parameterType="Required",
            direction="Input"
        )

        # =========================================================
        # OUTPUTS
        # =========================================================

        output_names = [

            ("Radiance B4", "out_rad4"),
            ("Radiance B5", "out_rad5"),
            ("Radiance B10", "out_rad10"),
            ("Radiance B11", "out_rad11"),

            ("Brightness Temperature B10", "out_bt10"),
            ("Brightness Temperature B11", "out_bt11"),

            ("NDVI", "out_ndvi"),
            ("Pv", "out_pv"),
            ("Emissivity", "out_emissivity"),

            ("LST B10", "out_lst10"),
            ("LST B11", "out_lst11"),

            ("Average LST", "out_avg_lst"),

            ("UHI", "out_uhi"),
            ("SUHI", "out_suhi"),
            ("UFTVI", "out_uftvi")
        ]

        output_parameters = []

        # Default filenames to prevent names such as
        # NDMC_LST_UHI_Analysis13, 14, 15...
        default_output_names = {

            "out_rad4": "Radiance_B4",
            "out_rad5": "Radiance_B5",
            "out_rad10": "Radiance_B10",
            "out_rad11": "Radiance_B11",

            "out_bt10": "Brightness_Temperature_B10",
            "out_bt11": "Brightness_Temperature_B11",

            "out_ndvi": "NDVI",
            "out_pv": "Pv",
            "out_emissivity": "Emissivity",

            "out_lst10": "LST_B10",
            "out_lst11": "LST_B11",

            "out_avg_lst": "Average_LST",

            "out_uhi": "UHI",
            "out_suhi": "SUHI",
            "out_uftvi": "UFTVI"
        }

        for display_name, parameter_name in output_names:

            output_parameter = arcpy.Parameter(
                displayName=display_name,
                name=parameter_name,
                datatype="DERasterDataset",
                parameterType="Required",
                direction="Output"
            )

            output_parameter.value = default_output_names[parameter_name]

            output_parameters.append(output_parameter)

        return [
            study_area,
            band4,
            band5,
            band10,
            band11,

            m4,
            a4,
            m5,
            a5,
            m10,
            a10,
            m11,
            a11,

            k1_10,
            k2_10,
            k1_11,
            k2_11

        ] + output_parameters

    # =============================================================
    # EXECUTE
    # =============================================================

    def execute(self, parameters, messages):

        arcpy.CheckOutExtension("Spatial")

        try:

            arcpy.env.overwriteOutput = True

            # =====================================================
            # INPUTS
            # =====================================================

            study_area = parameters[0].valueAsText

            band4 = Raster(parameters[1].valueAsText)
            band5 = Raster(parameters[2].valueAsText)
            band10 = Raster(parameters[3].valueAsText)
            band11 = Raster(parameters[4].valueAsText)

            # =====================================================
            # FACTORS
            # =====================================================

            m4 = float(parameters[5].value)
            a4 = float(parameters[6].value)

            m5 = float(parameters[7].value)
            a5 = float(parameters[8].value)

            m10 = float(parameters[9].value)
            a10 = float(parameters[10].value)

            m11 = float(parameters[11].value)
            a11 = float(parameters[12].value)

            # =====================================================
            # K1 / K2 CONSTANTS
            # =====================================================

            k1_10 = float(parameters[13].value)
            k2_10 = float(parameters[14].value)

            k1_11 = float(parameters[15].value)
            k2_11 = float(parameters[16].value)

            # =====================================================
            # OUTPUT PATHS
            # =====================================================

            out_rad4 = parameters[17].valueAsText
            out_rad5 = parameters[18].valueAsText
            out_rad10 = parameters[19].valueAsText
            out_rad11 = parameters[20].valueAsText

            out_bt10 = parameters[21].valueAsText
            out_bt11 = parameters[22].valueAsText

            out_ndvi = parameters[23].valueAsText
            out_pv = parameters[24].valueAsText
            out_emissivity = parameters[25].valueAsText

            out_lst10 = parameters[26].valueAsText
            out_lst11 = parameters[27].valueAsText

            out_avg_lst = parameters[28].valueAsText

            out_uhi = parameters[29].valueAsText
            out_suhi = parameters[30].valueAsText
            out_uftvi = parameters[31].valueAsText

            # =====================================================
            # EXTRACT BY MASK
            # =====================================================

            messages.addMessage(
                "Extracting Bands 4, 5, 10 and 11 by mask..."
            )

            b4 = ExtractByMask(
                band4,
                study_area
            )

            b5 = ExtractByMask(
                band5,
                study_area
            )

            b10 = ExtractByMask(
                band10,
                study_area
            )

            b11 = ExtractByMask(
                band11,
                study_area
            )

            # =====================================================
            # 1. RADIANCE
            # =====================================================

            messages.addMessage(
                "1A. Calculating Radiance for Band 4..."
            )

            rad4 = (
                (m4 * b4)
                + a4
            )

            rad4.save(out_rad4)

            messages.addMessage(
                "1B. Calculating Radiance for Band 5..."
            )

            rad5 = (
                (m5 * b5)
                + a5
            )

            rad5.save(out_rad5)

            messages.addMessage(
                "1C. Calculating Radiance for Band 10..."
            )

            rad10 = (
                (m10 * b10)
                + a10
            )

            rad10.save(out_rad10)

            messages.addMessage(
                "1D. Calculating Radiance for Band 11..."
            )

            rad11 = (
                (m11 * b11)
                + a11
            )

            rad11.save(out_rad11)

            # =====================================================
            # 2. BRIGHTNESS TEMPERATURE
            # =====================================================

            messages.addMessage(
                "2A. Calculating Brightness Temperature for Band 10..."
            )

            bt10 = (
                k2_10 /
                Ln(
                    k1_10 /
                    rad10
                )
            )

            bt10.save(out_bt10)

            messages.addMessage(
                "2B. Calculating Brightness Temperature for Band 11..."
            )

            bt11 = (
                k2_11 /
                Ln(
                    k1_11 /
                    rad11
                )
            )

            bt11.save(out_bt11)

            # =====================================================
            # 3. NDVI
            #
            # NDVI =
            # Float((B5_radiance - B4_radiance) /
            #       (B5_radiance + B4_radiance))
            # =====================================================

            messages.addMessage(
                "3. Calculating NDVI from Band 5 and Band 4 radiance..."
            )

            ndvi = Float(
                (rad5 - rad4) /
                (rad5 + rad4)
            )

            ndvi.save(out_ndvi)

            # =====================================================
            # 4. PROPORTION OF VEGETATION (Pv)
            #
            # Pv =
            # Power((NDVI-min)/(max-min), 2)
            # =====================================================

            messages.addMessage(
                "4. Calculating Proportion of Vegetation (Pv)..."
            )

            ndvi_min = float(
                arcpy.GetRasterProperties_management(
                    ndvi,
                    "MINIMUM"
                ).getOutput(0)
            )

            ndvi_max = float(
                arcpy.GetRasterProperties_management(
                    ndvi,
                    "MAXIMUM"
                ).getOutput(0)
            )

            if ndvi_max == ndvi_min:

                raise ValueError(
                    "NDVI maximum and minimum are equal. "
                    "Pv cannot be calculated."
                )

            pv = Power(
                (ndvi - ndvi_min) /
                (ndvi_max - ndvi_min),
                2
            )

            pv.save(out_pv)

            # =====================================================
            # 5. EMISSIVITY
            #
            # e = (0.02644 * Pv) + 0.96356
            # =====================================================

            messages.addMessage(
                "5. Calculating Emissivity..."
            )

            emissivity = (
                (0.02644 * pv)
                + 0.96356
            )

            emissivity.save(out_emissivity)

            # =====================================================
            # 6. LST BAND 10
            #
            # LST =
            # BT /
            # (1 + (0.0109 / 1.438 * 0.01439))
            # + Ln(e) - 273.15
            # =====================================================

            messages.addMessage(
                "6A. Calculating LST for Band 10..."
            )

            lst10 = (
                bt10 /
                (
                    1 +
                    (
                        (0.0109 / 1.438)
                        * 0.01439
                    )
                )
                + Ln(emissivity)
                - 273.15
            )

            lst10.save(out_lst10)

            # =====================================================
            # 6B. LST BAND 11
            # =====================================================

            messages.addMessage(
                "6B. Calculating LST for Band 11..."
            )

            lst11 = (
                bt11 /
                (
                    1 +
                    (
                        (0.0109 / 1.438)
                        * 0.01439
                    )
                )
                + Ln(emissivity)
                - 273.15
            )

            lst11.save(out_lst11)

            # =====================================================
            # 7. AVERAGE LST
            #
            # Avg_LST = (LST10 + LST11) / 2
            # =====================================================

            messages.addMessage(
                "7. Calculating Average LST..."
            )

            avg_lst = (
                lst10 +
                lst11
            ) / 2

            avg_lst.save(out_avg_lst)

            # =====================================================
            # 8. UHI
            #
            # UHI threshold =
            # mean + (0.5 * SD)
            # =====================================================

            messages.addMessage(
                "8. Calculating UHI..."
            )

            avg_mean = float(
                arcpy.GetRasterProperties_management(
                    avg_lst,
                    "MEAN"
                ).getOutput(0)
            )

            avg_std = float(
                arcpy.GetRasterProperties_management(
                    avg_lst,
                    "STD"
                ).getOutput(0)
            )

            uhi_threshold = (
                avg_mean +
                (0.5 * avg_std)
            )

            uhi = Con(
                avg_lst >= uhi_threshold,
                avg_lst
            )

            uhi.save(out_uhi)

            messages.addMessage(
                "UHI threshold = {}".format(
                    uhi_threshold
                )
            )

            # =====================================================
            # 9. SUHI
            #
            # SUHI =
            # (Avg_LST-min)/(max-min)
            # =====================================================

            messages.addMessage(
                "9. Calculating SUHI..."
            )

            lst_min = float(
                arcpy.GetRasterProperties_management(
                    avg_lst,
                    "MINIMUM"
                ).getOutput(0)
            )

            lst_max = float(
                arcpy.GetRasterProperties_management(
                    avg_lst,
                    "MAXIMUM"
                ).getOutput(0)
            )

            if lst_max == lst_min:

                raise ValueError(
                    "Average LST maximum and minimum are equal. "
                    "SUHI cannot be calculated."
                )

            suhi = (
                (avg_lst - lst_min) /
                (lst_max - lst_min)
            )

            suhi.save(out_suhi)

            # =====================================================
            # 10. UFTVI
            #
            # UFTVI =
            # (Avg_LST-avg)/avg
            # =====================================================

            messages.addMessage(
                "10. Calculating UFTVI..."
            )

            if avg_mean == 0:

                raise ValueError(
                    "Average LST mean is zero. "
                    "UFTVI cannot be calculated."
                )

            uftvi = (
                (avg_lst - avg_mean) /
                avg_mean
            )

            uftvi.save(out_uftvi)

            # =====================================================
            # COMPLETED
            # =====================================================

            messages.addMessage(
                "========================================"
            )

            messages.addMessage(
                "LST and UHI analysis completed successfully."
            )

            messages.addMessage(
                "========================================"
            )

        except Exception as e:

            arcpy.AddError(
                "LST/UHI Toolbox error: {}".format(e)
            )

            raise

        finally:

            arcpy.CheckInExtension("Spatial")
