# 1. PSSE: Overview and Documentation

## 1.1 Testcases Workbook Guide

### 1.1.1 Overview

The `testcases.xlsx` workbook is the model-independent PSSE MTB interface used to enter plant settings and define simulation cases. The workbook contains predefined case sets for RfG (Requirements for Generators) studies.

The workbook is used to provide the required plant settings, simulation case definitions, and event types for the PSSE MTB automation workflow.

The workbook contains the following sheets:

- **Settings:** Used to enter the required plant settings and configuration parameters.
- **RfG case sheets:** Used to define the predefined RfG simulation cases.
- **Events Types:** Defines the different types of events used in RfG simulation cases.

The Settings, RfG case sheets, and Events Types sheets provide the required information for configuring and executing the corresponding simulation studies through the PSSE MTB automation scripts.

### 1.1.2 Settings

**RfG Sheet: Input Parameters**

The yellow-highlighted cells in the RfG sheet represent the input parameters used by the PSSE MTB automation. These parameters define the plant characteristics, PSSE network configuration, generator model settings, grid strength conditions, and simulation requirements.

#### 1.1.2.1 General Plant Settings

| Parameter | Explanation |
|---|---|
| Projectname | Name of the project being simulated. |
| Pn | Rated active power of the plant in MW. |
| Uc | Connection voltage used during initialization to ensure that the simulation starts at the normal operating voltage rather than 1 pu. |
| Un | Nominal voltage of the plant. This voltage corresponds to 1 pu in simulations and results. |
| Frequency | Nominal grid frequency in Hz. |

#### 1.1.2.2 PSSE Network Configuration

| Parameter | Explanation |
|---|---|
| Grid impedance branch: From Bus | Sending-end bus number of the branch used to represent grid impedance (convention is to see from the grid). |
| Grid impedance branch: To Bus | Receiving-end bus number of the grid impedance branch. |
| Grid branch circuit identifier | Circuit identifier of the grid impedance branch. Normally an integer, with 1 as the default. |
| PoC Bus for voltage and frequency measurement | Bus number at the Point of Interconnection (POI) where voltage and frequency are measured. |
| P and Q measurement branch: From Bus | From-bus number of the branch used for active and reactive power measurements. |
| P and Q measurement branch: To Bus | To-bus number of the branch used for active and reactive power measurements. |
| Measurement branch circuit identifier | Circuit identifier of the P and Q measurement branch. Normally an integer, with 1 as the default. |

#### 1.1.2.3 Generator Configuration

| Parameter | Explanation |
|---|---|
| Multimachine Enable | Enables or disables the multimachine configuration. TRUE enables individual renewable machines, while FALSE uses a fully aggregated machine. |
| Generator Terminal Bus | Bus number where the fully aggregated generator machine is connected. |
| Machine Identifier | Identifier of the generator machine in the PSSE model. |
| PPC Bus | Bus number where the Power Plant Controller (PPC) model is connected. |
| PPC Model Name | Name of the PPC model used in the PSSE dynamic model. |

#### 1.1.2.4 PPC Model Configuration

These parameters identify the VAR and ICON indices used by the automation to communicate with the PPC model in PSSE.

| Parameter | Explanation |
|---|---|
| Pref VAR Index | VAR index of the PPC model's active power reference (Pref). |
| Qref VAR Index | VAR index of the PPC model's reactive power reference (Qref). |
| PFref VAR Index | VAR index of the PPC model's power factor reference (PFref). |
| Vref VAR Index | VAR index of the PPC model's voltage reference (Vref). |
| Qmode ICON Index | ICON index used to select the PPC reactive power control mode. |
| Pmode ICON Index | ICON index used to select the PPC active power control mode. |

**Qmode options:**

- 0: Reactive power control
- 1: Power factor control
- 2: Voltage slope control
- 3: Voltage control

**Pmode options:**

- 0: Normal power mode
- 1: Frequency control mode

#### 1.1.2.5 Grid Strength Configuration

| Parameter | Explanation |
|---|---|
| SBASE | PSSE system base value in MVA. |
| SCR min | Minimum Short Circuit Ratio (SCR) used for defining the grid strength condition. |
| SCR tuning | SCR value used for grid strength tuning. |
| SCR max | Maximum Short Circuit Ratio used for defining the grid strength condition. |
| X/R SCR min | X/R ratio corresponding to the minimum SCR condition. |
| X/R SCR tuning | X/R ratio corresponding to the SCR tuning condition. |
| X/R SCR max | X/R ratio corresponding to the maximum SCR condition. |

#### 1.1.2.6 Reactive Power Control

| Parameter | Explanation |
|---|---|
| Default Q mode | Defines the default reactive power control mode used by MTB. The Qmode signal from MTB remains constant. Available modes are Qref, Q(U), and Qpf. |

#### 1.1.2.7 PSSE Simulation Settings

| Parameter | Explanation |
|---|---|
| PSSE Timestep | Defines the simulation timestep used in PSSE, in seconds. |
| PSSE flat time | Defines the initial flat time in the PSSE simulation. The workbook specifies a minimum of 0.1 seconds. |
| PSSE Version | Specifies the major PSSE version used for the simulation. Enter only the major version number, such as 35 or 36. |

#### 1.1.2.8 Multimachine Generator Mapping

When the multimachine option is enabled, the workbook provides a generator mapping table containing the following yellow-highlighted fields:

| Parameter | Explanation |
|---|---|
| Connected at Terminal Bus | Specifies the PSSE terminal bus number at which each individual renewable generator is connected. |
| Machine Identifier | Specifies the machine identifier associated with each generator at its respective terminal bus. |

The table supports mapping of up to 15 renewable machines when the multimachine option is enabled.

### 1.1.3 RfG Cases Sheet: Test Case Configuration

The RfG Cases sheet contains the predefined simulation test cases used for evaluating the performance and compliance of generating plants against the applicable Requirements for Generators (RfG).

The test cases have been developed based on the CEA Technical Standards and the CTU List of Studies. They cover different operating conditions, grid disturbances, frequency variations, voltage variations, fault conditions, and plant control functionalities.

Each test case defines the initial operating conditions of the plant, the simulation environment, the grid strength, and a sequence of events to be applied during the simulation.

The test cases are predefined in the workbook, and users can select the required cases for execution through the PSSE MTB automation.

#### 1.1.3.1 Structure of the RfG Cases Sheet

Each row in the RfG Cases sheet represents one complete simulation test case.

The sheet is divided into three main sections:

1. **Test Case Configuration:** Defines the test case identification and simulation environment.
2. **Initial Operating Conditions:** Defines the initial plant operating point and grid conditions.
3. **Event Sequence:** Defines the events applied during the simulation, including their timing and parameters.

#### 1.1.3.2 Test Case Identification and Simulation Selection

| Column | Description |
|---|---|
| Rank | Unique ranking/identification number assigned to the test case. |
| RMS (PF) | Enables or disables execution of the test case in PowerFactory. |
| RMS (PSSE) | Enables or disables execution of the test case in PSSE. |
| EMT (PSCAD) | Enables or disables execution of the test case in PSCAD. |
| Name | Unique name assigned to the test case. Used to identify the test case in the automation workflow. |

The simulation selection columns determine which simulation environment will execute the corresponding test case. A test case can be enabled for one or more simulation environments depending on its applicability.

#### 1.1.3.3 Initial Operating Conditions

These parameters define the plant and grid operating conditions before the event sequence begins.

| Column | Description |
|---|---|
| U0 | Initial voltage operating point, expressed in pu on the nominal voltage (Un) base. |
| P0 | Initial active power operating point, expressed in pu on the plant rated active power (Pn) base. |
| Pmode | Defines the active power control mode used during the simulation. |
| Qmode | Defines the reactive power control mode used during the simulation. |
| Qref0 | Initial reactive power reference value used for the simulation. Its unit/base depends on the workbook/model implementation. |
| SCR0 | Initial Short Circuit Ratio (SCR) of the grid. |
| XR0 | Initial X/R ratio of the grid impedance. |
| Simulationtime | Total simulation duration in seconds. |

**Important:** The initial operating conditions determine the starting point of the simulation. The same disturbance can produce different responses depending on the initial active power, voltage, reactive power control mode, and grid strength.

#### 1.1.3.4 Event Sequence

The event sequence defines the disturbances and setpoint changes applied during the simulation. The workbook supports up to 12 events within a single test case.

Each event consists of four columns:

| Column | Description |
|---|---|
| Type | Defines the type of event to be applied. The available event types are listed in the Event Types sheet. |
| Time | Specifies the simulation time in seconds at which the event is initiated. |
| X1 | First event-specific parameter. Its meaning and unit depend on the selected event type. |
| X2 | Second event-specific parameter. Its meaning and unit depend on the selected event type. |

| Event Number | Columns |
|---|---|
| Event 1 | Type, Time, X1, X2 |
| Event 2 | Type, Time, X1, X2 |
| Event 3 | Type, Time, X1, X2 |
| Event 4 | Type, Time, X1, X2 |
| Event 5 | Type, Time, X1, X2 |
| Event 6 | Type, Time, X1, X2 |
| Event 7 | Type, Time, X1, X2 |
| Event 8 | Type, Time, X1, X2 |
| Event 9 | Type, Time, X1, X2 |
| Event 10 | Type, Time, X1, X2 |
| Event 11 | Type, Time, X1, X2 |
| Event 12 | Type, Time, X1, X2 |

Events are applied according to their specified simulation times. **If multiple events share the same time, their execution order must be checked against the automation code; the workbook alone does not establish a tie-breaking rule.**

An event can represent a change in voltage, frequency, active power reference, reactive power reference, grid impedance, phase angle, or a fault condition. The interpretation of X1 and X2 depends on the selected event type and is explained in the Event Types section.

#### 1.1.3.5 Additional Parameter

| Column | Description |
|---|---|
| V_POI | Additional Point of Interconnection voltage parameter provided in the test-case definition. Its unit/base and precise application must be confirmed from the automation code. |

#### 1.1.3.6 How a Test Case Is Formed

A test case is constructed by combining the initial plant operating conditions with a predefined sequence of grid disturbances or control reference changes.

1. **Define the Initial Operating Point:** Specify U0, P0, Pmode, Qmode and Qref0.
2. **Define the Grid Conditions:** Specify SCR0 and XR0.
3. **Select the Simulation Environment:** Enable RMS (PF), RMS (PSSE) and/or EMT (PSCAD).
4. **Define the Simulation Duration:** Specify the total simulation time.
5. **Define the Event Sequence:** Select event types, occurrence times, and X1/X2 parameters.
6. **Assign the Test Case Name:** Provide a unique descriptive name.

The resulting row represents a complete simulation scenario that can be processed by the PSSE MTB automation.

#### 1.1.3.7 Example of a Test Case

**LVRT_0.85_P1_3p** represents a Low Voltage Ride Through (LVRT) simulation involving a three-phase fault.

| Parameter | Value | Meaning |
|---|---|---|
| U0 | 1.0 pu | Initial voltage |
| P0 | 1.0 pu | Initial active power |
| Pmode | No P(f) | Active power frequency control disabled |
| Qmode | Q(U) | Voltage-dependent reactive power control |
| Qref0 | 0 | Initial reactive power reference |
| SCR0 | 5 | Initial grid strength |
| XR0 | 10 | Initial grid X/R ratio |
| Simulationtime | 20 s | Total simulation duration |

**Event Sequence:**

| Event | Type | Time | X1 | X2 |
|---|---|---|---|---|
| 1 | Voltage | 0 s | 1.0 pu | 0 |
| 2 | Voltage | 10 s | 1.0 pu | 0 |
| 3 | 3p fault | 10 s | 0.85 pu | 3 s |

**Explanation:**

- The simulation starts with the plant operating at nominal voltage and rated active power.
- Initial grid conditions are SCR 5 and X/R 10.
- Voltage is maintained at 1.0 pu before the fault.
- At 10 seconds, a three-phase fault is applied, producing 0.85 pu residual voltage for 3 seconds.
- The simulation continues to capture the plant response and voltage recovery.

**Note:** Events 2 and 3 both specify 10 s. Confirm their ordering in the automation implementation.

#### 1.1.3.8 Test Case Naming Convention

For **LVRT_0.85_P1_3p**:

- **LVRT:** Low Voltage Ride Through.
- **0.85:** Residual voltage level during the fault.
- **P1:** Initial active power operating point of 1 pu.
- **3p:** Three-phase fault.

The naming convention helps identify the test scenario without inspecting every parameter in the row.

## 1.2 Quickstart: PSS®E MTB

### 1.2.1 System Requirements and Initial Setup

| Step | Activity |
|---|---|
| 1 | Initial MTB setup and dependency installation: once per PC |
| 2 | Prepare and check the .sav and .dyr files |
| 3 | Configure the Settings and RfG cases worksheets |
| 4 | Clear the seven_cases folder |
| 5 | Run the PSS®E automation |
| 6 | Configure the plotter and generate plots |
| 7 | Review output folders and troubleshoot if needed |

### 1.2.2 Preparing the MTB

Complete the initial setup before running the test cases.

1. Install the dependencies listed in `requirements.txt`. Open PowerShell, Command Prompt or a terminal in the MTB project folder and run:

   ```bash
   pip install -r requirements.txt
   ```

2. Copy the plant's `.sav` and `.dyr` files into the `mtb_psse_dea_v3.0` folder.

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/psse/image1.png" width="620" />

*Figure 1. Installing the dependencies with pip in PowerShell.*

### 1.2.3 Prepare the PSS®E Model

#### 1.2.3.1 Required Structure of the .sav File

The network in the `.sav` file must follow the arrangement below:

**DTL → Measurement/Dummy Bus → Measurement Branch → POI Bus → SCR Branch → Grid Bus → Grid Generator**

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/psse/image2.png" width="620" />

*Figure 2. Example network showing the Measurement bus (MEAS), POI bus and Grid bus (INF_GRID).*

- In most cases, the PPC model is connected to the POI bus. Make sure the bus number in the `.dyr` file matches the POI bus number.
- If no R and X values are required for the SCR branch, leave those fields blank; the automation will fill them in. Also remove any R and X values defined in the grid generator before running the automation.
- A dummy bus can be created by splitting the POI bus. The branch between the POI bus and Measurement/Dummy bus must have zero impedance.

#### 1.2.3.2 Checks Before Running: .sav File

- All renewable machines must be in Standard QT/QB mode.
- Fully relax Q limits of all machines by setting Qmax and Qmin to the maximum and minimum values permitted for each machine, to set the Q operating point.
- In the Misc section, ensure input transmission line parameters are in per unit (pu), not ohms.

#### 1.2.3.3 Checks Before Running: .dyr File

- Ensure the PPC model's power-flow measurement is configured from the Measurement (MEAS) bus to the POI bus, the branch used for P and Q measurement.
- Ensure the `CON(_+52)` index holding Plant MVA is populated.

> **Model check:** Confirm the `.sav` network arrangement and `.dyr` settings before moving to workbook configuration.

### 1.2.4 Configure testcases.xlsx

Only two worksheets are currently used: **Settings** and **RfG cases**.

#### 1.2.4.1 Settings Worksheet

| Parameter | Description / value to enter |
|---|---|
| Pn | Connectivity quantum (rated power) at the POI. |
| Un, Uc | Voltage levels. |
| Grid impedance branch (SCR branch) | From bus = Grid bus; To bus = POI bus. View from the grid side. |
| POC | POI bus. |
| Measurement branch (P and Q measurement) | From bus = POI bus; To bus = Measurement/Dummy bus. |
| Generator Terminal Bus | Grid bus to which the grid generator is connected. |
| PPC Bus | Bus to which the PPC is connected. |
| Flat time | Initialization time. |
| Time step | DELT value specified in solution parameters. |
| Generators | For each generator, enter the inverter/SVG bus and Machine ID. |

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/psse/image3.png" width="620" />

*Figure 3. Pn, Uc and Un.*

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/psse/image4.png" width="620" />

*Figure 4. Grid impedance branch, POC bus, P and Q measurement branch, Generator Terminal Bus and PPC Bus.*

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/psse/image5.png" width="620" />

*Figure 5. Time step and flat time.*

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/psse/image6.png" width="400" />

*Figure 6. Generator bus and Machine ID table.*

#### 1.2.4.2 RfG Cases Worksheet

No changes are required in this worksheet. It contains all 34 CTU study tests. If needed, modify test parameters such as event time and fault value.

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/psse/image7.png" width="620" />

*Figure 7. RfG cases worksheet.*

### 1.2.5 Prepare the seven_cases Folder

Once settings are complete, delete all files **inside** the `seven_cases` folder. Keep the folder itself. The seven steady-state cases are regenerated for the plant when MTB runs.

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/psse/image8.png" width="620" />

*Figure 8. Select and delete all files inside the seven_cases folder.*

> **Important:** Delete the contents of `seven_cases` only after plant settings and model checks are complete. Do not delete the folder itself.

### 1.2.6 Run the MTB

1. Run `main_PSSE.py` from the `mtb_psse_dea_v3.0` folder, using an IDE or terminal:

   ```bash
   python main_PSSE.py
   ```

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/psse/image9.png" width="620" />

*Figure 9. Starting the MTB with python main_PSSE.py.*

2. After a successful start, the MTB window opens. The left side configures and runs PSS®E; the right side configures and runs the plotter.

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/psse/image10.png" width="620" />

*Figure 10. MTB main window: PSS®E settings on the left and plotter settings on the right.*

#### 1.2.6.1 Configure and Execute PSS®E

| Interface field | What to specify |
|---|---|
| Casesheet Path | `testcases.xlsx` in the current project folder. |
| PSSE Location | `PSSBIN` folder inside the PSS®E installation directory. |
| PSSE Project Folder Path | Folder containing `main_PSSE.py` (`mtb_psse_dea_v3.0`). |
| .sav and .dyr files | Locations of base model files. |

3. Click **Save Config**. Saved configuration is automatically loaded for later runs of the same project.
4. Click **Run execute_PSSE** to start simulations.

#### 1.2.6.2 Check the PSS®E Execution Outputs

- `PSSE_results` contains result CSV files.
- `PSSE_cases` contains `.sav` and `.dyr` files for every case.

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/psse/image11.png" width="620" />

*Figure 11. The PSSE_results folder with one CSV file per case.*

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/psse/image12.png" width="620" />

*Figure 12. The PSSE_cases folder with one folder per case.*

### 1.2.7 Plotter Tool

1. Point **PSSE Results** to the `PSSE_results` folder containing CSV files.
2. Leave **PSCAD Results** and **PF Results** blank for now.
3. Select the required axis unit.
4. Select output format: **HTML** or **PDF**.
5. Save the configuration and click **Run Plotter**.

Generated plots are saved in the `results` folder in the selected format.

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/psse/image13.png" width="620" />

*Figure 13. The results folder with generated HTML plots.*

### 1.2.8 Description of the Folders

| Folder | Contents |
|---|---|
| seven_cases | Seven steady-state case files. |
| results | HTML pages and plots. |
| PSSE_results | One CSV file per case. |
| PSSE_code | Python scripts of MTB. |
| PSSE_cases | All files for each case: `.sav`, `.dyr`, `.snp`, `.plb`, `.outx`. |

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/psse/image14.png" width="460" />

*Figure 14. Output folders in the project folder.*

### 1.2.9 Troubleshooting

If the program fails, a pop-up window shows the error, which can be traced to its original cause. The progress window also displays execution information.

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/psse/image15.jpg" width="620" />

*Figure 15. Example error pop-up and traceback in the progress window.*

#### 1.2.9.1 IC Suspect

An IC suspect warning means that initial conditions of a case look doubtful.

- The progress window shows the warning, but the run continues with remaining cases.
- An IC suspects summary is created in `PSSE_cases`, listing affected cases and suspect details.
- Each case also has its own log containing its suspects.

#### 1.2.9.2 Seven Cases Error

If MTB cannot bring the seven steady-state cases to required P, Q and V values:

- The error appears in the progress window and execution stops.
- A summary is written to `seven_cases`, showing which cases failed and why.

Review the summary, correct plant data or model, delete files inside `seven_cases` and run MTB again.

> **Troubleshooting sequence:** Read the error and relevant summary/log, correct the identified model or input issue, then clear generated `seven_cases` files and rerun MTB.

## 1.3 Quickstart: PSS®E Plotter Tool

The HTML results page provides an interactive interface for navigating simulation ranks and analysing graphical plots. Users can move between ranks, inspect electrical parameters over time and zoom into specific portions of plots.

### 1.3.1 Results Page Overview

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/psse/image16.jpg" width="620" />

*Figure 1. HTML results page showing rank navigation, More Ranks dropdown and simulation plots.*

### 1.3.2 Rank Navigation

#### 1.3.2.1 Previous Rank

The **Previous Rank** button opens results for the immediately preceding available rank without returning to the main results directory.

#### 1.3.2.2 Next Rank

The **Next Rank** button opens results for the next available rank and supports sequential review.

#### 1.3.2.3 More Ranks

The **More Ranks** dropdown lists additional ranks (for example, Rank 7, 12, 17, 22, 27, 32 and 37). Selecting one opens that rank directly.

### 1.3.3 Graphical Plots

The page plots measured electrical quantities over time, including voltage, current components, power at the Point of Connection (POC), and frequency.

- **Voltage plots:** Show voltage at available measurement points and/or sequence quantities, including dips and recovery.
- **Total current (I tot):** Total current during simulation.
- **Reactive current (I reactive):** Reactive-current response.
- **Active current (I active):** Active-current response.
- **Active power at POC (Ppoc):** Active power at the Point of Connection.
- **Reactive power at POC (Qpoc):** Reactive power at the Point of Connection.
- **Frequency (f):** Frequency deviations and response.

The horizontal axis represents simulation time in seconds. The vertical axis represents the plotted quantity and unit indicated on each plot.

### 1.3.4 Interactive Plot Controls

- **Zoom in:** Select or drag across a plot region to enlarge it.
- **Zoom out:** Reduce the zoom level.
- **Pan:** Move the visible plot area.
- **Reset axes:** Restore the original view.
- **Hover information:** View corresponding data values where supported.

### 1.3.5 Plot Legends

Legends identify signals represented by plotted curves. Where supported, clicking a legend entry shows or hides its signal to focus on selected parameters.

### 1.3.6 Using the Results Page

1. Use **Previous Rank** or **Next Rank** to move through available ranks.
2. Use **More Ranks** to jump directly to a rank.
3. Review voltage, current, power and frequency plots.
4. Zoom into the time interval of interest.
5. Use the legend to isolate or compare signals where supported.
6. Reset plot axes to return to the original view.

The HTML results page combines rank navigation with interactive plots for reviewing simulation results and electrical responses.
