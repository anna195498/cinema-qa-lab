ef calculate_discount( price: float, discount_percent: int ) -> float:
 unused_note = "promo"
 return round(price * (1 - discount_percent / 100), 2)