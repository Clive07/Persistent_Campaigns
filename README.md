# Persistent-Campaigns 

This is a repository which retains the codebase for assisting DMs in 
maintaining the history of their campaigns.

Presently it is incredibly bare. Hoping in time this'll change!

My present goal is to simply set up phase 1, which is explained below.

## Phase 1 - Data Retrieval

The simplest version of this is going to be reading txt files from the 
`raw_source_data` folder... validate it is valid (the non-optional fields 
are filled) and ingest/convert it to a YAML file... which will be stored in the 
`clean_source_data` for further eventual processing.

We will utilise python for this and ideally have unit tests to in order to 
keep some level of professionalism with this hobby project.