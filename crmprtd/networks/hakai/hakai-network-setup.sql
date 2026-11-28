-- SQL to get database set up for Hakai Institute precipitation data

-- Add the Hakai Institute network.
INSERT INTO meta_network (network_name, description, virtual, publish, col_hex)
SELECT 'Hakai', 'Hakai Institute', NULL, TRUE, '#800080';

-- Add the rain variable to the Hakai network.
INSERT INTO meta_vars (
    net_var_name, unit, standard_name, cell_method, precision,
    long_description, display_name, short_name, network_id
)
SELECT 'rain', 'mm', 'thickness_of_rainfall_amount', 'time: sum', NULL,
       'Rainfall measurement', 'Rainfall', 'rain', network_id
FROM meta_network
WHERE network_name = 'Hakai';

-- Add the Hakai quality flags
INSERT INTO meta_native_flag (flag_name, description, network_id, value, discard)
SELECT 'Hakai_AV', 'Accepted Value: value has been assessed and deemed acceptable by technician', network_id, 'AV', FALSE
FROM meta_network WHERE network_name = 'Hakai';

INSERT INTO meta_native_flag (flag_name, description, network_id, value, discard)
SELECT 'Hakai_EV', 'Estimated Value: value has been estimated using simple linear regression', network_id, 'EV', FALSE
FROM meta_network WHERE network_name = 'Hakai';

INSERT INTO meta_native_flag (flag_name, description, network_id, value, discard)
SELECT 'Hakai_MV', 'Missing Value: no measured value available because of equipment failure etc.', network_id, 'MV', TRUE
FROM meta_network WHERE network_name = 'Hakai';

INSERT INTO meta_native_flag (flag_name, description, network_id, value, discard)
SELECT 'Hakai_SVC', 'Suspicious Value Delete: value is clearly suspect and should be discarded', network_id, 'SVC', TRUE
FROM meta_network WHERE network_name = 'Hakai';

INSERT INTO meta_native_flag (flag_name, description, network_id, value, discard)
SELECT 'Hakai_SVD', 'Suspicious Value Caution: value appears suspect, use with caution', network_id, 'SVD', TRUE
FROM meta_network WHERE network_name = 'Hakai';

INSERT INTO meta_native_flag (flag_name, description, network_id, value, discard)
SELECT 'Hakai_CE', 'Calibration Event: crew on-site for gauge calibration', network_id, 'CE', TRUE
FROM meta_network WHERE network_name = 'Hakai';

INSERT INTO meta_native_flag (flag_name, description, network_id, value, discard)
SELECT 'Hakai_PV', 'Persistent Value: potential gauge blockage/malfunction', network_id, 'PV', TRUE
FROM meta_network WHERE network_name = 'Hakai';

INSERT INTO meta_native_flag (flag_name, description, network_id, value, discard)
SELECT 'Hakai_SE', 'Range exceedance', network_id, 'SE', TRUE
FROM meta_network WHERE network_name = 'Hakai';

INSERT INTO meta_native_flag (flag_name, description, network_id, value, discard)
SELECT 'Hakai_SV', 'Suspicious Value: automatically increased based on five second data', network_id, 'SV', TRUE
FROM meta_network WHERE network_name = 'Hakai';



