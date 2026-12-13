# Input boolean entities
ECO_MODE_ENTITY = "input_boolean.eco_mode"
AWAY_MODE_ENTITY = "input_boolean.away_mode"

# HVAC entities
DHW_TEMPERATURE_ENTITY = "sensor.heishamon_tank_temperature"
INDOOR_TEMPERATURE_ENTITY = "sensor.heishamon_z1_actual_temperature"
OUTDOOR_TEMPERATURE_ENTITY = "sensor.heishamon_outside_ambient_temperature"

DHW_ENTITY = "water_heater.panasonic_heat_pump_main_dhw_target_temp"
DHW_TEMP_ENTITY = "sensor.panasonic_heat_pump_main_dhw_temp"
HEATING_ENTITY = "climate.panasonic_heat_pump_main_z1_temp"
MAIN_TEMP_ENTITY = "sensor.panasonic_heat_pump_main_z1_temp"
COOLING_ENTITY = "climate.panasonic_heat_pump_main_z1_temp_cooling"

DHW_DELTA_TEMP_ENTITY = "number.panasonic_heat_pump_main_dhw_heat_delta"

HEATING_CURVE_TARGET_HIGH_TEMP_ENTITY = "number.panasonic_heat_pump_main_z1_heat_curve_target_high_temp"
HEATING_CURVE_TARGET_LOW_TEMP_ENTITY = "number.panasonic_heat_pump_main_z1_heat_curve_target_low_temp"

TEMPERATURE_ADJUSTMENT_ENTITY = "input_number.heat_pump_temperature_adjustment"

# Solar/Battery entities
BATTERY_SOC_ENTITY = "sensor.solis_modbus_battery_soc"

BATTERY_RESERVE_SOC_ENTITY = "number.solis_modbus_backup_soc"
BATTERY_MAX_CHARGE_CURRENT_ENTITY = "number.solis_modbus_battery_max_charge_current"
BATTERY_MAX_DISCHARGE_CURRENT_ENTITY = "number.solis_modbus_battery_max_discharge_current"
INVERTER_STORAGE_MODE_ENTITY = "select.solis_modbus_storage_mode"
SLOT1_DISCHARGE_ENABLED_ENTITY = "switch.solis_modbus_grid_time_of_use_discharge_period_1"
SLOT1_DISCHARGE_START_TIME_ENTITY = "time.solis_modbus_grid_time_of_use_discharge_start_slot_1"
SLOT1_DISCHARGE_END_TIME_ENTITY = "time.solis_modbus_grid_time_of_use_discharge_end_slot_1"
SLOT1_DISCHARGE_CURRENT_ENTITY = "number.solis_modbus_grid_time_of_use_discharge_battery_current_slot_1"

EXCESS_ENERGY_ENTITY = "input_boolean.solar_excess_energy_mode"
BATTERY_FULL_CHARGE_ENTITY = "timer.solar_battery_full_charge"

# Weather entities
WEATHER_FORECAST_ENTITY = "sensor.weather_forecast"

# Energy price entities
PRICE_FORECAST_TODAY_ENTITY = "sensor.rce_pse_price"
PRICE_FORECAST_TOMORROW_ENTITY = "sensor.rce_pse_tomorrow_price"

# Solar forecast entities
PV_FORECAST_TODAY_ENTITY = "sensor.solcast_pv_forecast_forecast_today"
PV_FORECAST_TOMORROW_ENTITY = "sensor.solcast_pv_forecast_forecast_tomorrow"


def is_heating_enabled(state: str) -> bool:
    return state.lower() == "heat"


def is_cooling_enabled(state: str) -> bool:
    return state.lower() == "cool"
