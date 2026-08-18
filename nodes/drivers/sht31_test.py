# ------------------------
# HAY QUE REVISAR (es test)
# ----------------------


from time import sleep_ms


class SHT31:
    ADDRESS = 0x44
    MEASURE_COMMAND = b"\x2C\x06"

    def __init__(self, i2c, address=ADDRESS):
        self.i2c = i2c
        self.address = address

    @staticmethod
    def _calculate_crc(data):
        crc = 0xFF

        for value in data:
            crc ^= value

            for _ in range(8):
                if crc & 0x80:
                    crc = ((crc << 1) ^ 0x31) & 0xFF
                else:
                    crc = (crc << 1) & 0xFF

        return crc

    def is_available(self):
        return self.address in self.i2c.scan()

    def read(self):
        self.i2c.writeto(self.address, self.MEASURE_COMMAND)
        sleep_ms(20)

        data = self.i2c.readfrom(self.address, 6)

        temperature_data = data[0:2]
        humidity_data = data[3:5]

        if self._calculate_crc(temperature_data) != data[2]:
            raise OSError("CRC incorrecto en temperatura")

        if self._calculate_crc(humidity_data) != data[5]:
            raise OSError("CRC incorrecto en humedad")

        raw_temperature = (data[0] << 8) | data[1]
        raw_humidity = (data[3] << 8) | data[4]

        temperature_c = -45 + (175 * raw_temperature / 65535)
        humidity_pct = 100 * raw_humidity / 65535

        return temperature_c, humidity_pct