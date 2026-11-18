# A. Working with .psout files

## A.1 Introduction

The [.psout format](https://www.pscad.com/knowledge-base/article/733) is a modern, proprietary binary format introduced in PSCAD V5 for storing EMTDC simulation data. It replaces legacy text-based `.out` files, offering significantly smaller file sizes, faster read/write speeds, and the ability to store multiple hierarchical simulation runs, including sequential and parallel results, in a single file.

## A.2 PSOUT Reader

`.psout` files can be viewed from within PSCAD using the [PSOUT Reader](https://www.pscad.com/knowledge-base/article/734).

<p align="left">
<img width="1000" alt="image" src="https://github.com/user-attachments/assets/64f6ce92-57d5-4444-be9c-8ee067c47350" />
</p>

## A.3 Enerplot

MHI also provides [Enerplot](https://www.mhi.ca/products/enerplot), which can be used for plotting `.psout` files and for post-processing data using the Python [mhi.enerplot](https://pypi.org/project/mhi-enerplot/) library.

<p align="left">
<img width="1000" alt="image" src="https://github.com/user-attachments/assets/b558316b-fc3c-498d-9fa5-d40a9a8cc32d" />
</p>

## A.4 MTB library functions and scripts

The MTB plotter uses the lower-level [mhi-psout](https://pypi.org/project/mhi-psout/) Python library through a small set of higher-level helper functions in [process_psout.py](https://github.com/Energinet-SimTools/MTB/blob/main/plotter/process_psout.py). These helpers make it easier to extract and plot `.psout` signals.

These library functions are:

* __getPsoutSignal__: used by __getPsoutSignals__ to obtain the time-domain values and the values of a signal or signal array.
* __getPsoutSignals__: extracts a list of signals as a [Pandas](https://pandas.pydata.org/) [DataFrame](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html).
* __findPsoutSignalPath__: finds the relative signal path name or names for a specified signal name.

Two scripts are also provided:

* [convert_psout_to_csv](https://github.com/Energinet-SimTools/MTB/blob/main/utility_scripts/convert_psout_to_csv.py): extracts all signals listed in [figureSetup.csv](https://github.com/Energinet-SimTools/MTB/blob/main/plotter/figureSetup.csv) from `.psout` files and converts them to human-readable `.csv` format.
* [list_psout_signals](https://github.com/Energinet-SimTools/MTB/blob/main/utility_scripts/list_psout_signals.py): lists all signals and their relative signal paths in a `.psout` file.

### A.4.1 Script examples

* For more information on using [convert_psout_to_csv](https://github.com/Energinet-SimTools/MTB/blob/main/utility_scripts/convert_psout_to_csv.py), call the script from the command line with `-h` or `--help`, e.g.

```
E:\Users\PRW\SAAI\Solbakke_TSO\MTB>py utility_scripts\convert_psout_to_csv.py -h
usage: convert_psout_to_csv [-h] [-p [PSOUTFOLDER]] [-o [OUTPUTROOTFOLDER]]
                            [-f [FIGURESETUPPATH]] [-c [COMPRESSIONTYPE]] [-q]
                            [-v]

Convert .psout to .csv with optional compression if required

options:
  -h, --help            show this help message and exit
  -p, --psoutFolder [PSOUTFOLDER]
                        the folder where the .psout files are located
  -o, --outputRootFolder [OUTPUTROOTFOLDER]
                        the output root folder where the date-time stamped
                        folder will be created and the [compressed] .csv files
                        will be saved
  -f, --figureSetupPath [FIGURESETUPPATH]
                        the path to the figureSetup.csv file
  -c, --compressionType [COMPRESSIONTYPE]
                        the output compression type e.g. .zip, .bz2, .gz or
                        .xz
  -q, --quiet           run quietly
  -v, --version         show program's version number and exit
```

See also [7.9 Convert .psout files to CSV](7.-Quickstart-Python-Utility-Scripts#79-convert-psout-files-to-csv).

* To list all signals and their relative signal paths in a `.psout` file using [list_psout_signals](https://github.com/Energinet-SimTools/MTB/blob/main/utility_scripts/list_psout_signals.py),

```
E:\Users\PRW\SAAI\Solbakke_TSO\MTB>py utility_scripts\list_psout_signals.py export\MTB_27042026160858\Solbakke_88.psout

Signal Hierarchy for: Solbakke_88.psout
======================================================================

[ MAIN CANVAS SIGNALS ]
  ...
  mtb_GroundTRF1

[ SUB-MODULE SIGNALS ]
  ...
  MTB\fft_neg_Id_pu
  MTB\fft_neg_Imag_pu
  MTB\fft_neg_Iq_pu
  MTB\fft_neg_Vmag_pu
  MTB\fft_pos_Id_pu
  MTB\fft_pos_Imag_pu
  MTB\fft_pos_Iq_pu
  MTB\fft_pos_Vmag_pu
  MTB\init_brk
  MTB\meas_Ia_kA
  MTB\meas_Ia_pu
  MTB\meas_Ib_kA
  MTB\meas_Ib_pu
  MTB\meas_Ic_kA
  MTB\meas_Ic_pu
  MTB\meas_Vab_pu
  MTB\meas_Vag_kV
  MTB\meas_Vag_pu
  MTB\meas_Vbc_pu
  ...
```

### A.4.2 Function examples

* If the relative signal path of the signals in a `.psout` file is known, the __getPsoutSignals__ function can be used to extract a list of signals from the `.psout` file into a [Pandas](https://pandas.pydata.org/) [DataFrame](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html), e.g.

```
In [1]: getPsoutSignals('..\\export\\MTB_27042026160858\\Solbakke_88.psout',['MTB\meas_Ia_pu', 'MTB\meas_Ib_pu', 'MTB\meas_Ic_pu'])
Out[1]: 
       time  MTB\meas_Ia_pu  MTB\meas_Ib_pu  MTB\meas_Ic_pu
0     0.000        0.000000        0.000000        0.000000
1     0.001        0.000267        0.000734        0.000512
2     0.002        0.000632        0.000996        0.000524
3     0.003        0.001027        0.001116        0.000651
4     0.004        0.001383        0.001169        0.000919
    ...             ...             ...             ...
8496  8.496        1.000203        0.999704        0.999979
8497  8.497        1.000204        0.999704        0.999979
8498  8.498        1.000204        0.999704        0.999979
8499  8.499        1.000204        0.999704        0.999978
8500  8.500        1.000204        0.999704        0.999978

[8501 rows x 4 columns]
```

* The [plotter.py](https://github.com/Energinet-SimTools/MTB/blob/main/plotter/plotter.py) script uses the __findPsoutSignalPath__ function to check the location of the MTB instance in case it is not placed directly on the `Main` canvas, e.g.

```
In [2]: findPsoutSignalPath('..\\export\\MTB_27042026160858\\HVK_Agg_1.psout','mtb_s_pavail_pu')
Out[2]: ['External_Grid\\MTB']
```

  As there can only be one MTB per project, MTB signals in [figureSetup.csv](https://github.com/Energinet-SimTools/MTB/blob/main/plotter/figureSetup.csv) need only be specified as __MTB\mtb_s_pavail_pu__. If the MTB is not located directly on the `Main` canvas, all MTB signals are automatically mapped to the correct relative path, e.g. __External_Grid\MTB\mtb_s_pavail_pu__ as per the above example.

* All signal names are not necessarily unique, i.e. for Unit measurement blocks with __Use legacy Unit measurement signal naming = False__ in [config.ini](https://github.com/Energinet-SimTools/MTB/blob/main/plotter/config.ini), these signals have to be specified with their correct relative path signal names in [figureSetup.csv](https://github.com/Energinet-SimTools/MTB/blob/main/plotter/figureSetup.csv) in order to correctly specify which signal is meant to be plotted, e.g.

```
In [3]: findPsoutSignalPath('..\\export\\MTB_27042026160858\\Solbakke_88.psout','fft_pos_Id_pu')
Out[3]: ['Unit', 'MTB', 'Unit_2', 'Unit_1']
```
