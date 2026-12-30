# fm-efl-faces

Fill FM 27 facepack gaps for EFL players in your save, mainly the U18/U21 lads, but also includes lower-league squad players with missing faces.
The player list comes from the save itself, not an external database


## Pipeline
1. Export all EFL players (name, club, age, unique_id) form the FM27 save.
2. Diff against UIDs already covered by existing facepacks.
3. Source headshots independently (club academy pages prioritised).
4. Batch background removal and crop to cut-out style.
5. Generate config.xml and build the pack.


Faces images won't be included in this repo for copyright purposes; scripts and UID data only. Generated pack stays local.  
