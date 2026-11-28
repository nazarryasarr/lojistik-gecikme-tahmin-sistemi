SELECT
    shipping_mode,
    COUNT(*) AS toplam_sevkiyat,
    SUM(late_delivery_risk) AS geciken_sevkiyat,
    ROUND(AVG(late_delivery_risk)*100,2) AS gecikme_orani_yuzde
FROM shipments
GROUP BY shipping_mode
ORDER BY gecikme_orani_yuzde DESC;




