# CAZymes Annotation
## dbCAN installation
* Create environment
```bash
conda create -n dbcan_env python=3.9
```
```bash
conda activate dbcan_env
```
* Install dbCAN
```bash
conda install dbcan -c conda-forge -c bioconda 
```
## Database setup
* Create database directory
```bash
mkdir db
```
```bash
cd db
```
1. Download file: `CAZyDB.07262023.fa` 
[[from here]](https://pro.unl.edu/dbCAN2/browse_download.php?path=Databases/V12)

* rename and setup
```bash
mv CAZyDB.07262023.fa CAZyDB.fa && diamond makedb --in CAZyDB.fa -d CAZy 
```
2.  Download file: `dbCAN-HMMdb-V12.txt`
[[from here]](https://pro.unl.edu/dbCAN2/browse_download.php?path=Databases/V12)
    * rename and setup
```bash
mv dbCAN-HMMdb-V12.txt dbCAN.txt && hmmpress dbCAN.txt 
```
3. Download file: `dbCAN_sub.hmm` [[from here]](https://pro.unl.edu/dbCAN2/browse_download.php?path=Databases).     
    * then run
```bash
hmmpress dbCAN_sub.hmm 
```
4. Download file: `tcdb.fa` [[from here]](https://pro.unl.edu/dbCAN2/browse_download.php?path=Databases/V12)
    * then run
```bash
diamond makedb --in tcdb.fa -d tcdb 
```
5. Download file: `tf-1.hmm` [[from here]](https://pro.unl.edu/dbCAN2/browse_download.php?path=Databases/V12)
    * then run
```bash
hmmpress tf-1.hmm 
```
6. Download file: `tf-2.hmm` [[from here]](https://pro.unl.edu/dbCAN2/browse_download.php?path=Databases/V12)
    * then run
```bash
hmmpress tf-2.hmm 
```
7. Download file: `stp.hmm` [[from here]](https://pro.unl.edu/dbCAN2/browse_download.php?path=Databases/V12)
    * then run
```bash
hmmpress stp.hmm 
```
8. Download file: `fam-substrate-mapping-08012023.tsv` [[from here]](https://pro.unl.edu/dbCAN2/browse_download.php?path=Databases)
```bash
mv fam-substrate-mapping-08012023.tsv fam-substrate-mapping.tsv 
```
9. Download file: `CAZyID_subfam_mapping.tsv` [[from here]](https://pro.unl.edu/dbCAN2/browse_download.php?path=Databases)

10. Download file: `subfam_EC_mapping.tsv` [[from here]](https://pro.unl.edu/dbCAN2/browse_download.php?path=Databases)

11. Download file: `PUL.faa` [[from here]](https://pro.unl.edu/dbCAN2/browse_download.php?path=Databases)
```bash
makeblastdb -in PUL.faa -dbtype prot 
```
12. Download file: `dbCAN-PUL_12-12-2023.xlsx ` [[from here]](https://pro.unl.edu/dbCAN2/browse_download.php?path=Databases)
```bash
mv dbCAN-PUL_12-12-2023.xlsx dbCAN-PUL.xlsx 
```
13. Download file: `dbCAN-PUL.tar.gz` [[from here]](https://pro.unl.edu/dbCAN2/browse_download.php?path=Databases)
```bash
tar xvf dbCAN-PUL.tar.gz && rm dbCAN-PUL.tar.gz 
```
```bash
$ cd ..
```
## Input preparetion
* create new directory for input
```bash
mkdir input-dbcan &
cd input-dbcan
```
* Prepare input files from prokka
    * amino acid file .faa
    * annotated genbank format.gff
```bash
# rename faa 
mv oldname1.fasta newname1.faa
```
```bash
# rename gff
mv oldname1.gff3 newname1.gff
```
## Run dbCAN Annotation
* go back to main directory
```bash
cd ..
```
* CAZymes annotation 
```bash
run_dbcan input-dbcan/newname1.faa protein -c input-dbcan/newname1.gff --cgc_substrate --tools all --out_dir newname1.dbCAN --dia_cpu 24 --hmm_cpu 24 --dbcan_thread 24
```
## PostRun Analysis
### Overview Matrix Summary
* create new output directory
```bash
mkdir analysis
```
* copy overview file overview.txt from newname.dbCAN directory
* paste into analysis directory
* rename as strain1.txt
```bash
cp newname1.dbCAN/overview.txt analysis/strain1.txt
cp newname2.dbCAN/overview.txt analysis/strain2.txt
cp newname3.dbCAN/overview.txt analysis/strain3.txt
```
* download dbCAN_statistics_multi_en.py to analysis directory
* calculate summary matrix
```bash
python dbCAN_statistics_multi_en.py -in '*.txt'
```
* the output file `aggregated_family_category_statistics.txt` will be created
### CAZyme Family Clustring Plot
* Download `Family.py`
* Copy matrix from `aggregated_family_category_statistics.txt` and paste in #2 section of `Family.py`
* Then run
```bash
python Family.py
```
* `CAZyme_Class_Summary.svg` will be generate which can be edited in inkscape
### CAZyme SubFamily Clustering Plot
* Download `Class-family.py`
* Copy matrix from `aggregated_family_category_statistics.txt` and paste in #2 section of `Class-family.py`
* Then run
```bash
python Class-family.py
```
* `cazyme_(Class)_heatmap.svg.svg` will be generate which can be edited in inkscape
### Substrate Matching Table
* `dbcan.sub.hmm.out`
