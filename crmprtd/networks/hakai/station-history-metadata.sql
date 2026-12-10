-- Fill in history metadata for Hakai stations

UPDATE meta_history h SET province = 'BC', freq = '5-minute',station_name = 'WSN693_703', elev = 449
FROM meta_station s JOIN meta_network n ON s.network_id = n.network_id
WHERE h.station_id = s.station_id AND n.network_name = 'Hakai' AND s.native_id = 'WSN693_703';

UPDATE meta_history h SET province = 'BC', freq = '5-minute',station_name = 'SSN693', elev = 51
FROM meta_station s JOIN meta_network n ON s.network_id = n.network_id
WHERE h.station_id = s.station_id AND n.network_name = 'Hakai' AND s.native_id = 'SSN693';

UPDATE meta_history h SET province = 'BC', freq = '5-minute',station_name = 'WSN703', elev = 42
FROM meta_station s JOIN meta_network n ON s.network_id = n.network_id
WHERE h.station_id = s.station_id AND n.network_name = 'Hakai' AND s.native_id = 'WSN703';

UPDATE meta_history h SET province = 'BC', freq = '5-minute',station_name = 'WSN703_708', elev = 289
FROM meta_station s JOIN meta_network n ON s.network_id = n.network_id
WHERE h.station_id = s.station_id AND n.network_name = 'Hakai' AND s.native_id = 'WSN703_708';

UPDATE meta_history h SET province = 'BC', freq = '5-minute',station_name = 'SSN708', elev = 12
FROM meta_station s JOIN meta_network n ON s.network_id = n.network_id
WHERE h.station_id = s.station_id AND n.network_name = 'Hakai' AND s.native_id = 'SSN708';

UPDATE meta_history h SET province = 'BC', freq = '5-minute',station_name = 'SSN626', elev = 13
FROM meta_station s JOIN meta_network n ON s.network_id = n.network_id
WHERE h.station_id = s.station_id AND n.network_name = 'Hakai' AND s.native_id = 'SSN626';

UPDATE meta_history h SET province = 'BC', freq = '5-minute',station_name = 'WSN626', elev = 78
FROM meta_station s JOIN meta_network n ON s.network_id = n.network_id
WHERE h.station_id = s.station_id AND n.network_name = 'Hakai' AND s.native_id = 'WSN626';

UPDATE meta_history h SET province = 'BC', freq = '5-minute',station_name = 'Reference Station', elev = 43
FROM meta_station s JOIN meta_network n ON s.network_id = n.network_id
WHERE h.station_id = s.station_id AND n.network_name = 'Hakai' AND s.native_id = 'Reference Station';

UPDATE meta_history h SET province = 'BC', freq = '5-minute',station_name = 'PruthDock', elev = 5
FROM meta_station s JOIN meta_network n ON s.network_id = n.network_id
WHERE h.station_id = s.station_id AND n.network_name = 'Hakai' AND s.native_id = 'PruthDock';

UPDATE meta_history h SET province = 'BC', freq = '5-minute',station_name = 'Lookout', elev = 63
FROM meta_station s JOIN meta_network n ON s.network_id = n.network_id
WHERE h.station_id = s.station_id AND n.network_name = 'Hakai' AND s.native_id = 'Lookout';

UPDATE meta_history h SET province = 'BC', freq = '5-minute',station_name = 'SSN1015', elev = 17
FROM meta_station s JOIN meta_network n ON s.network_id = n.network_id
WHERE h.station_id = s.station_id AND n.network_name = 'Hakai' AND s.native_id = 'SSN1015';

UPDATE meta_history h SET province = 'BC', freq = '5-minute',station_name = 'WSN819_1015', elev = 331
FROM meta_station s JOIN meta_network n ON s.network_id = n.network_id
WHERE h.station_id = s.station_id AND n.network_name = 'Hakai' AND s.native_id = 'WSN819_1015';

UPDATE meta_history h SET province = 'BC', freq = '5-minute',station_name = 'SSN819', elev = 79
FROM meta_station s JOIN meta_network n ON s.network_id = n.network_id
WHERE h.station_id = s.station_id AND n.network_name = 'Hakai' AND s.native_id = 'SSN819';

UPDATE meta_history h SET province = 'BC', freq = '5-minute',station_name = 'Hecate', elev = 477
FROM meta_station s JOIN meta_network n ON s.network_id = n.network_id
WHERE h.station_id = s.station_id AND n.network_name = 'Hakai' AND s.native_id = 'Hecate';

UPDATE meta_history h SET province = 'BC', freq = '5-minute',station_name = 'WSN844', elev = 90
FROM meta_station s JOIN meta_network n ON s.network_id = n.network_id
WHERE h.station_id = s.station_id AND n.network_name = 'Hakai' AND s.native_id = 'WSN844';

UPDATE meta_history h SET province = 'BC', freq = '5-minute',station_name = 'Ethel', elev = 3
FROM meta_station s JOIN meta_network n ON s.network_id = n.network_id
WHERE h.station_id = s.station_id AND n.network_name = 'Hakai' AND s.native_id = 'Ethel';

UPDATE meta_history h SET province = 'BC', freq = '5-minute',station_name = 'Quadra', elev = 11
FROM meta_station s JOIN meta_network n ON s.network_id = n.network_id
WHERE h.station_id = s.station_id AND n.network_name = 'Hakai' AND s.native_id = 'Quadra';
