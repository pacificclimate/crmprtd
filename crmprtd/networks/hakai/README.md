# Hakai Institute Data Processor

This is a somewhat nonstandard data process. It is intended for one-time use on a prexisting set of data files. The "download" step does not download files, but formats them for easier processing in the normalize step.

## Setting up for a one-time data ingestion

CRMPrtd does not create networks, variables, or network flags. Those should be added to the database before adding observations. the hakai-network-setup.sql script does this.