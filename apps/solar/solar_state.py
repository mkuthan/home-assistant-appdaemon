from dataclasses import dataclass
from datetime import time

from solar.storage_mode import StorageMode
from units.battery_current import BatteryCurrent
from units.battery_soc import BatterySoc
from units.celsius import Celsius
from units.energy_price import EnergyPrice


@dataclass(frozen=True)
class SolarState:
    battery_soc: BatterySoc  # current battery state of charge
    battery_full_charge_timer_state: str  # current battery full-charge timer state
    battery_reserve_soc: BatterySoc  # configured battery reserve state of charge
    battery_max_charge_current: BatteryCurrent  # configured maximum battery charge current
    battery_max_discharge_current: BatteryCurrent  # configured maximum battery discharge current
    indoor_temperature: Celsius  # actual indoor temperature
    outdoor_temperature: Celsius  # unused
    is_away_mode: bool  # away mode status
    is_eco_mode: bool  # eco mode status
    inverter_storage_mode: StorageMode  # current inverter storage mode
    is_slot1_discharge_enabled: bool  # whether slot 1 discharge is enabled
    slot1_discharge_start_time: time  # discharge start time for slot 1
    slot1_discharge_end_time: time  # discharge end time for slot 1
    slot1_discharge_current: BatteryCurrent  # discharge current for slot 1
    hvac_heating_mode: str  # heating mode
    hvac_heating_temperature: Celsius  # heating setpoint
    hourly_price: EnergyPrice  # current hourly energy price
    is_excess_energy_mode_enabled: bool  # excess energy mode status
    pv_forecast_today: list  # today's PV forecast
    pv_forecast_tomorrow: list  # tomorrow's PV forecast
    weather_forecast: list | None  # weather forecast data
    price_forecast_today: list | None  # today's energy price forecast
    price_forecast_tomorrow: list | None  # tomorrow's energy price forecast
