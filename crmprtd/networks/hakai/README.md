# Hakai Institute Data Processor

This is a somewhat nonstandard data process. It is intended for one-time use on a prexisting set of data files. The "download" step does not download files, but formats already existant files for easier processing in the normalize step.

## Setting up for a one-time data ingestion

### Prepopulating the database

CRMPrtd expects the database to contain an entry for the network for which data is being ingested, along with any variables and native flags associated with that network. For this data, the `hakai-network-setup.sql` script inserts that data,

CRMPrtd does insert stations and station histories as needed if the `-I` argument is passed to the `crpmrtd_process`.

### Manually calling the process

Instead of using the usual cron job, you can just call the download process  do something like:

```
crmprtd_download -N hakai -d data-directory/ -n metadata-directory/ -a crmprtd/networks/hakai/station_aliases.csv | crmprtd_process -N hakai -c postgresql://user:password@server/database -I
```

## After data ingestion

### Station metadata

While data ingestion creates stations as needed, they will be missing some metadata needed to display on the station data web portal. You will need to set province, freq, and station_name. Setting elev is nice if you have the data.

For this network, station-history-metadata.sql fills in the station metadata.


### Refresh Matviews

Several matviews provide cached information on observations to the PCDS backend, and may need to be refreshed after a data insertion. 

```
REFRESH MATERIALIZED VIEW crmp.station_obs_stats_mv;
REFRESH MATERIALIZED VIEW crmp.vars_per_history_mv;
REFRESH MATERIALIZED VIEW crmp.obs_count_per_month_history_mv;
REFRESH MATERIALIZED VIEW crmp.climo_obs_count_mv;
```

### Clear cached data
We use dragonfly to cache database results. You will have the delete the cache entries for dev-met-data-portal-pcds:stations:* and dev-met-data-portal-pcds:stations:* in order to start seeing your new network. Instructions are in Confluence.