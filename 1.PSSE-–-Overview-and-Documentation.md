## **1. PSSE – Overview and Documentation**

### **1.1 Testcases Workbook Guide**

1.1.1. overview

The testcases.xlsx workbook is the model-independent PSSE MTB interface used to enter plant settings and define simulation cases. The workbook contains predefined case sets for RfG (Requirements for Generators) studies.

The workbook is used to provide the required plant settings, simulation case definitions, and event types for the PSSE MTB automation workflow.

The workbook contains the following sheets:

- Settings – Used to enter the required plant settings and configuration parameters.

- RfG case sheets – Used to define the predefined RfG simulation cases.

- Events Types – Defines the different types of events used in RfG simulation cases.

The Settings, RfG case sheets, and Events Types sheets provide the required information for configuring and executing the corresponding simulation studies through the PSSE MTB automation scripts.

1.1.2 settings

### **1.1.2.1 RFG Sheet – Input Parameters**

The yellow-highlighted cells in the RFG sheet represent the input parameters used by the PSSE MTB automation. These parameters define the plant characteristics, PSSE network configuration, generator model settings, grid strength conditions, and simulation requirements.

#### **2.2.2.1 General Plant Settings**

| **Parameter** | **Explanation** |
|----|----|
| Projectname | Name of the project being simulated. |
| Pn | Rated active power of the plant in MW. |
| Uc | Connection voltage used during initialization to ensure that the simulation starts at the normal operating voltage rather than 1 pu. |
| Un | Nominal voltage of the plant. This voltage corresponds to 1 pu in simulations and results. |
| Frequency | Nominal grid frequency in Hz. |

#### **2.2.2.2 PSSE Network Configuration**

| **Parameter** | **Explanation** |
|----|----|
| Grid impedance branch: From Bus | Sending-end bus number of the branch used to represent grid impedance (convention is to see from the grid). |
| Grid impedance branch: To Bus | Receiving-end bus number of the grid impedance branch. |
| Grid branch circuit identifier | Circuit identifier of the grid impedance branch. Normally an integer, with 1 as the default. |
| PoC Bus for voltage and frequency measurement | Bus number at the Point of Interconnection (POI) where voltage and frequency are measured. |
| P and Q measurement branch: From Bus | From-bus number of the branch used for active and reactive power measurements. |
| P and Q measurement branch: To Bus | To-bus number of the branch used for active and reactive power measurements. |
| Measurement branch circuit identifier | Circuit identifier of the P and Q measurement branch. Normally an integer, with 1 as the default. |

#### **2.2.2.3 Generator Configuration**

| **Parameter** | **Explanation** |
|----|----|
| Multimachine Enable | Enables or disables the multimachine configuration. TRUE enables individual renewable machines, while FALSE uses a fully aggregated machine. |
| Generator Terminal Bus | Bus number where the fully aggregated generator machine is connected. |
| Machine Identifier | Identifier of the generator machine in the PSSE model. |
| PPC Bus | Bus number where the Power Plant Controller (PPC) model is connected. |
| PPC Model Name | Name of the PPC model used in the PSSE dynamic model. |

#### **1.2.2.4 PPC Model Configuration**

These parameters identify the VAR and ICON indices used by the automation to communicate with the PPC model in PSSE.

| **Parameter** | **Explanation** |
|----|----|
| Pref VAR Index | VAR index of the PPC model's active power reference (Pref). |
| Qref VAR Index | VAR index of the PPC model's reactive power reference (Qref). |
| PFref VAR Index | VAR index of the PPC model's power factor reference (PFref). |
| Vref VAR Index | VAR index of the PPC model's voltage reference (Vref). |
| Qmode ICON Index | ICON index used to select the PPC reactive power control mode. |
| Pmode ICON Index | ICON index used to select the PPC active power control mode. |

**Qmode options:**

- 0 – Reactive power control

- 1 – Power factor control

- 2 – Voltage slope control

- 3 – Voltage control

**Pmode options:**

- 0 – Normal power mode

- 1 – Frequency control mode

#### **2.2.2.5 Grid Strength Configuration**

| **Parameter** | **Explanation** |
|----|----|
| SBASE | PSSE system base value in MVA. |
| SCR min | Minimum Short Circuit Ratio (SCR) used for defining the grid strength condition. |
| SCR tuning | SCR value used for grid strength tuning. |
| SCR max | Maximum Short Circuit Ratio used for defining the grid strength condition. |
| X/R SCR min | X/R ratio corresponding to the minimum SCR condition. |
| X/R SCR tuning | X/R ratio corresponding to the SCR tuning condition. |
| X/R SCR max | X/R ratio corresponding to the maximum SCR condition. |

#### **2.2.2.6 Reactive Power Control**

| **Parameter** | **Explanation** |
|----|----|
| Default Q mode | Defines the default reactive power control mode used by MTB. The Qmode signal from MTB remains constant. Available modes are Qref, Q(U), and Qpf. |

#### **2.2.2.7 PSSE Simulation Settings**

| **Parameter** | **Explanation** |
|----|----|
| PSSE Timestep | Defines the simulation timestep used in PSSE, in seconds. |
| PSSE flat time | Defines the initial flat time in the PSSE simulation. The workbook specifies a minimum of 0.1 seconds. |
| PSSE Version | Specifies the major PSSE version used for the simulation. Enter only the major version number, such as 35 or 36. |

#### **2.2.2.8 Multimachine Generator Mapping**

When the multimachine option is enabled, the workbook provides a generator mapping table containing the following yellow-highlighted fields:

| **Parameter** | **Explanation** |
|----|----|
| Connected at Terminal Bus | Specifies the PSSE terminal bus number at which each individual renewable generator is connected. |
| Machine Identifier | Specifies the machine identifier associated with each generator at its respective terminal bus. |

The table supports mapping of up to 15 renewable machines when the multimachine option is enabled.

### **2.2.3 RfG Cases Sheet – Test Case Configuration**

The RfG Cases sheet contains the predefined simulation test cases used for evaluating the performance and compliance of generating plants against the applicable Requirements for Generators (RfG).

The test cases have been developed based on the CEA Technical Standards and the CTU List of Studies. They cover different operating conditions, grid disturbances, frequency variations, voltage variations, fault conditions, and plant control functionalities.

Each test case defines the initial operating conditions of the plant, the simulation environment, the grid strength, and a sequence of events to be applied during the simulation.

The test cases are predefined in the workbook, and users can select the required cases for execution through the PSSE MTB automation.

#### **2.2.3.1 Structure of the RfG Cases Sheet**

Each row in the RfG Cases sheet represents one complete simulation test case.

The sheet is divided into three main sections:

1.  **Test Case Configuration:** Defines the test case identification and simulation environment.

2.  **Initial Operating Conditions:** Defines the initial plant operating point and grid conditions.

3.  **Event Sequence:** Defines the events applied during the simulation, including their timing and parameters.

#### **2.2.3.2 Test Case Identification and Simulation Selection**

| **Column** | **Description** |
|----|----|
| Rank | Unique ranking/identification number assigned to the test case. |
| RMS (PF) | Enables or disables execution of the test case in PowerFactory. |
| RMS (PSSE) | Enables or disables execution of the test case in PSSE. |
| EMT (PSCAD) | Enables or disables execution of the test case in PSCAD. |
| Name | Unique name assigned to the test case. Used to identify the test case in the automation workflow. |

The simulation selection columns determine which simulation environment will execute the corresponding test case.

A test case can be enabled for one or more simulation environments depending on its applicability.

#### **2.2.3.3 Initial Operating Conditions**

These parameters define the plant and grid operating conditions before the event sequence begins.

| **Column** | **Description** |
|----|----|
| U0 | Initial voltage operating point, expressed in pu on the nominal voltage (Un) base. |
| P0 | Initial active power operating point, expressed in pu on the plant rated active power (Pn) base. |
| Pmode | Defines the active power control mode used during the simulation. |
| Qmode | Defines the reactive power control mode used during the simulation. |
| Qref0 | Initial reactive power reference value used for the simulation. |
| SCR0 | Initial Short Circuit Ratio (SCR) of the grid. |
| XR0 | Initial X/R ratio of the grid impedance. |
| Simulationtime | Total simulation duration in seconds. |

**Important:** The initial operating conditions determine the starting point of the simulation. The same disturbance can produce different responses depending on the initial active power, voltage, reactive power control mode, and grid strength.

#### **2.2.3.4 Event Sequence**

The event sequence defines the disturbances and setpoint changes applied during the simulation.

The workbook supports up to 12 events within a single test case.

Each event consists of four columns:

| **Column** | **Description** |
|----|----|
| Type | Defines the type of event to be applied. The available event types are listed in the Event Types sheet. |
| Time | Specifies the simulation time in seconds at which the event is initiated. |
| X1 | First event-specific parameter. Its meaning and unit depend on the selected event type. |
| X2 | Second event-specific parameter. Its meaning and unit depend on the selected event type. |

The event columns are repeated sequentially:

| **Event Number** | **Columns**        |
|------------------|--------------------|
| Event 1          | Type, Time, X1, X2 |
| Event 2          | Type, Time, X1, X2 |
| Event 3          | Type, Time, X1, X2 |
| Event 4          | Type, Time, X1, X2 |
| Event 5          | Type, Time, X1, X2 |
| Event 6          | Type, Time, X1, X2 |
| Event 7          | Type, Time, X1, X2 |
| Event 8          | Type, Time, X1, X2 |
| Event 9          | Type, Time, X1, X2 |
| Event 10         | Type, Time, X1, X2 |
| Event 11         | Type, Time, X1, X2 |
| Event 12         | Type, Time, X1, X2 |

The events are applied in chronological order according to their specified simulation times.

An event can represent a change in voltage, frequency, active power reference, reactive power reference, grid impedance, phase angle, or a fault condition.

The interpretation of X1 and X2 depends on the selected event type and is explained in the Event Types section.

#### **2.2.3.5 Additional Parameter**

| **Column** | **Description** |
|----|----|
| V_POI | Additional Point of Interconnection voltage parameter provided in the test-case definition. |

The precise application of this parameter should be documented according to its implementation in the automation code.

#### **2.2.3.6 How a Test Case Is Formed**

A test case is constructed by combining the initial plant operating conditions with a predefined sequence of grid disturbances or control reference changes.

The test case definition follows these steps:

**Step 1 – Define the Initial Operating Point**

Specify the initial voltage (U0), active power (P0), active power control mode (Pmode), reactive power control mode (Qmode), and initial reactive power reference (Qref0).

**Step 2 – Define the Grid Conditions**

Specify the initial grid strength using SCR0 and XR0.

**Step 3 – Select the Simulation Environment**

Enable the required simulation environment using the RMS (PF), RMS (PSSE), and EMT (PSCAD) columns.

**Step 4 – Define the Simulation Duration**

Specify the total simulation time.

**Step 5 – Define the Event Sequence**

Select the required event types and specify their occurrence times and corresponding X1 and X2 parameters.

**Step 6 – Assign the Test Case Name**

Provide a unique name that identifies the purpose and conditions of the test case.

The resulting row represents a complete simulation scenario that can be processed by the PSSE MTB automation.

#### **2.2.3.7 Example of a Test Case**

Consider the following predefined test case:

**LVRT_0.85_P1_3p**

This test case represents a Low Voltage Ride Through (LVRT) simulation involving a three-phase fault.

Its configuration is as follows:

| **Parameter**  | **Value** | **Meaning**                              |
|----------------|-----------|------------------------------------------|
| U0             | 1.0 pu    | Initial voltage                          |
| P0             | 1.0 pu    | Initial active power                     |
| Pmode          | No P(f)   | Active power frequency control disabled  |
| Qmode          | Q(U)      | Voltage-dependent reactive power control |
| Qref0          | 0         | Initial reactive power reference         |
| SCR0           | 5         | Initial grid strength                    |
| XR0            | 10        | Initial grid X/R ratio                   |
| Simulationtime | 20 s      | Total simulation duration                |

**Event Sequence:**

| **Event** | **Type** | **Time** | **X1**  | **X2** |
|-----------|----------|----------|---------|--------|
| 1         | Voltage  | 0 s      | 1.0 pu  | 0      |
| 2         | Voltage  | 10 s     | 1.0 pu  | 0      |
| 3         | 3p fault | 10 s     | 0.85 pu | 3 s    |

**Explanation of the Test Case:**

- The simulation starts with the plant operating at nominal voltage and rated active power.

- The initial grid conditions are established using SCR 5 and X/R 10.

- The voltage is maintained at 1.0 pu before the fault.

- At 10 seconds, a three-phase fault is applied.

- The fault produces a residual voltage of 0.85 pu and remains active for 3 seconds.

- The simulation continues to capture the plant response and voltage recovery.

This illustrates how the initial operating conditions and event sequence together form a complete RfG test case.

#### **2.2.3.8 Test Case Naming Convention**

The test cases use descriptive names to identify their primary purpose and operating conditions.

For example:

**LVRT_0.85_P1_3p**

The naming convention can be interpreted as follows:

- **LVRT:** Low Voltage Ride Through.

- **0.85:** Residual voltage level during the fault.

- **P1:** Initial active power operating point of 1 pu.

- **3p:** Three-phase fault.

The naming convention makes it easier to identify the test scenario without having to inspect every parameter in the corresponding row.

Clarify event ordering at identical timesAdd units for Qref0 and V_POI

### **2.3 Quickstart PSSE MTB** 

# **1. System Requirements and Initial Setup Quick workflow**

| **Step** | **Activity**                                                |
|----------|-------------------------------------------------------------|
| **1**    | Initial MTB setup and dependency installation – once per PC |
| **2**    | Prepare and check the .sav and .dyr files                   |
| **3**    | Configure the Settings and RfG cases worksheets             |
| **4**    | Clear the seven_cases folder                                |
| **5**    | Run the PSS®E automation                                    |
| **6**    | Configure the plotter and generate plots                    |
| **7**    | Review output folders and troubleshoot if needed            |

# **1. Preparing the MTB**

Complete the initial setup before running the test cases.

1.  Install the dependencies listed in requirements.txt. Open PowerShell, Command Prompt or a terminal in the MTB project folder and run:

> pip install -r requirements.txt

2.  Copy the plant's .sav and .dyr files into the mtb_psse_dea_v3.0 folder.

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/image1.png" style="width:6.39583in;height:1.22917in" />

*Figure 1. Installing the dependencies with pip in PowerShell.*

# **2. Prepare the PSS®E model**

## **2.1 Required structure of the .sav file**

The network in the .sav file must follow the arrangement below:

**DTL — Measurement/Dummy Bus — Measurement Branch — POI Bus — SCR Branch — Grid Bus — Grid Generator**

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/image2.png" style="width:6.35417in;height:1.79167in" />

*Figure 2. Example network showing the Measurement bus (MEAS), POI bus and Grid bus (INF_GRID).*

- In most cases, the PPC model is connected to the POI bus. Make sure the bus number specified in the .dyr file matches the POI bus number in this structure.

- If no R and X values are required for the SCR branch, leave those fields blank; the automation will fill them in. Also remove any R and X values defined in the grid generator before running the automation.

- A dummy bus can be created by splitting the POI bus. The branch between the POI bus and the Measurement/Dummy bus must have zero impedance. This is one possible way to build the structure.

## **2.2 Checks before running the automation – .sav file**

- All renewable machines must be in Standard QT/QB mode.

- Fully relax the Q limits of all machines by setting Qmax and Qmin to the maximum and minimum values permitted for each machine. This is required to set the Q operating point.

- In the Misc section, make sure the input transmission line parameters are specified in per unit (pu), not in ohms.

## **2.3 Checks before running the automation – .dyr file**

- Make sure the PPC model's power-flow measurement is configured from the Measurement (MEAS) bus to the POI bus. This is the branch used for P and Q measurement.

- Make sure the CON(\_+52) index that holds the Plant MVA value is populated. It must not be empty.

| **Model check** Confirm the .sav network arrangement and the .dyr settings before moving to the workbook configuration. |
|----|

# **3. Configure testcases.xlsx**

Only two worksheets are currently used: Settings and RfG cases.

## **3.1 Settings worksheet**

The following parameters are plant-specific. Enter values that correspond to the plant's PSS®E model.

| **Parameter** | **Description / value to enter** |
|----|----|
| **Pn** | Connectivity quantum (rated power) to be specified at the POI. |
| **Un, Uc** | Voltage levels. |
| **Grid impedance branch (SCR branch)** | From bus = Grid bus; To bus = POI bus. View the network from the grid side: the first bus encountered from the grid side is the From bus. |
| **POC** | The POI bus. |
| **Measurement branch (P and Q measurement)** | From bus = POI bus; To bus = Measurement/Dummy bus. This follows the same convention, viewing the network from the grid towards the plant. |
| **Generator Terminal Bus** | The Grid bus to which the grid generator is connected. |
| **PPC Bus** | The bus to which the PPC is connected. |
| **Flat time** | Initialization time. |
| **Time step** | The DELT value specified in the solution parameters. |
| **Generators** | For each generator, enter the bus to which the inverter/SVG is connected, together with its Machine ID. |

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/image3.png" style="width:6.25in;height:0.42708in" />

*Figure 3. Pn, Uc and Un.*

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/image4.png" style="width:6.35417in;height:1.78125in" />

*Figure 4. Grid impedance branch, POC bus, P and Q measurement branch, Generator Terminal Bus and PPC Bus.*

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/image5.png" style="width:6in;height:0.22917in" />

*Figure 5. Time step and flat time.*

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/image6.png" style="width:3.69792in;height:2.21875in" />

*Figure 6. Generator bus and Machine ID table.*

## **3.2 RfG cases worksheet**

No changes are required in this worksheet. It contains all 34 CTU study tests. If needed, you can still modify test parameters such as the event time and the fault value.

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/image7.png" style="width:6.39583in;height:0.85417in" />

*Figure 7. RfG cases worksheet.*

# **4. Prepare the seven_cases folder**

Once all settings are complete, delete all files inside the seven_cases folder. Keep the folder itself. The seven steady-state cases are then regenerated for your plant when the MTB runs.

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/image8.png" style="width:6.39583in;height:1.9375in" />

*Figure 8. Select and delete all files inside the seven_cases folder.*

| **Important** Delete the contents of seven_cases only after the plant settings and model checks are complete. Do not delete the folder itself. |
|----|

# **5. Run the MTB**

3.  Run main_PSSE.py, located in the mtb_psse_dea_v3.0 folder. You can run it from an IDE or from a Command Prompt/terminal.

> python main_PSSE.py

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/image9.png" style="width:6.40625in;height:0.45833in" />

*Figure 9. Starting the MTB with python main_PSSE.py.*

4.  After a successful start, the MTB window opens. The left side is used to configure and run PSS®E; the right side is used to configure and run the plotter.

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/image10.png" style="width:6.39583in;height:3.47917in" />

*Figure 10. MTB main window – PSS®E settings on the left and plotter settings on the right.*

## **5.1 Configure and execute PSS®E**

Fill in the PSS®E settings on the left side of the MTB window:

| **Interface field** | **What to specify** |
|----|----|
| **Casesheet Path** | The testcases.xlsx file in the project folder you are currently using. |
| **PSSE Location** | The PSSBIN folder inside the PSS®E installation directory (under Program Files). |
| **PSSE Project Folder Path** | The folder that contains main_PSSE.py (the mtb_psse_dea_v3.0 folder). |
| **.sav and .dyr files** | The locations of your base model files. |

5.  Click Save Config to store these paths. If you run the same project again, the saved configuration is loaded automatically.

6.  Click Run execute_PSSE to start the simulations.

## **5.2 Check the PSS®E execution outputs**

When the run finishes:

- The PSSE_results folder contains the result CSV files.

- The PSSE_cases folder contains the .sav and .dyr files for every case.

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/image11.png" style="width:6.19792in;height:4.22917in" />

*Figure 11. The PSSE_results folder with one CSV file per case.*

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/image12.png" style="width:6.19792in;height:4.23958in" />

*Figure 12. The PSSE_cases folder with one folder per case.*

# **6. Plotter tool**

7.  PSSE Results – point this to the existing PSSE_results folder, which contains the CSV files.

8.  Leave the PSCAD Results and PF Results fields blank for now.

9.  Select the required axis unit.

10. Select the output format: HTML or PDF.

11. Save the configuration and click Run Plotter.

The generated plots are saved in the results folder in the chosen format (HTML or PDF).

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/image13.png" style="width:6.20833in;height:4.64583in" />

*Figure 13. The results folder with the generated HTML plots.*

# **7. Description of the folders**

| **Folder** | **Contents** |
|----|----|
| **seven_cases** | The seven steady-state case files. |
| **results** | HTML pages and plots. |
| **PSSE_results** | One CSV file per case. |
| **PSSE_code** | The Python scripts of the MTB. |
| **PSSE_cases** | All files for each case: .sav, .dyr, .snp, .plb and .outx. |

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/image14.png" style="width:4.60417in;height:1.02083in" />

*Figure 14. Output folders in the project folder.*

# **8. Troubleshooting**

If the program fails at any point, a pop-up window shows the error, which can be traced back to its original cause. The progress window also displays execution information.

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/image15.jpg" style="width:6.35417in;height:3.5625in" />

*Figure 15. Example error pop-up and traceback in the progress window.*

## **8.1 IC suspect**

An IC suspect warning means that the initial conditions of a case look doubtful.

- The progress window of the user interface shows the warning, but the run continues with the remaining cases.

- An IC suspects summary is created in the PSSE_cases folder. It lists the affected cases and the details of each suspect condition.

- Each case also has its own log containing its suspects.

## **8.2 Seven cases error**

The MTB first creates the seven steady-state cases. If it cannot bring them to the required P, Q and V values:

- The error is shown in the progress window and the execution stops.

- A summary is written to the seven_cases folder, showing which cases failed and why.

In this situation, review the summary, correct the plant data or the model, delete the files in the seven_cases folder and run the MTB again.

| **Troubleshooting sequence** Read the error message and relevant summary/log first. Correct the identified model or input issue before clearing the generated seven_cases files and rerunning MTB. |
|----|

### 

### 

### 

### **2.4 QuickStart PSSE Plotter Tool**

The HTML results page provides an interactive interface for navigating between simulation ranks and analysing simulation outputs through graphical plots. Users can move between available ranks, inspect electrical parameters over the simulation period, and zoom into specific portions of the plots for a closer examination.

**1. Results Page Overview**

<img src="https://raw.githubusercontent.com/ctuilconn4/MTB/main/images/image16.jpg" style="width:6.27083in;height:3.17708in" />

*Figure 1. HTML results page showing rank navigation, the More Ranks dropdown and simulation plots.*

**2. Rank Navigation**

**2.1 Previous Rank**

The Previous Rank button opens the results for the immediately preceding available rank. It allows users to move backwards through the rank sequence without returning to the main results directory.

**2.2 Next Rank**

The Next Rank button opens the results for the next available rank. It supports sequential review of simulation results across the available ranks.

**2.3 More Ranks**

The More Ranks dropdown lists additional available ranks, as illustrated in Figure 1 (for example, Rank 7, Rank 12, Rank 17, Rank 22, Rank 27, Rank 32 and Rank 37). Selecting an entry takes the user directly to that rank, avoiding the need to navigate through every intermediate rank.

**3. Graphical Plots**

The page presents simulation outputs as plots showing how measured electrical quantities change with time. The available plots include voltage-related quantities, current components, power at the Point of Connection (POC), and frequency.

**Voltage plots:** Show voltage variation at the available measurement points and/or voltage sequence quantities. They help users examine voltage dips, changes during a disturbance and subsequent recovery.

**Total current (I tot):** Shows the variation of total current during the simulation.

**Reactive current (I reactive):** Shows the reactive component of current and helps examine the plant's reactive-current response.

**Active current (I active):** Shows the active component of current and helps examine the plant's active-current response.

**Active power at POC (Ppoc):** Shows active power measured at the Point of Connection.

**Reactive power at POC (Qpoc):** Shows reactive power measured at the Point of Connection.

**Frequency (f):** Shows frequency variation during the simulation, allowing frequency deviations and the response to be examined.

The horizontal axis represents simulation time in seconds. The vertical axis represents the corresponding plotted quantity and its unit, as indicated on each plot.

**4. Interactive Plot Controls**

**Zoom in:** Select or drag across a region of a plot to enlarge that portion and inspect the response in greater detail.

**Zoom out:** Reduce the zoom level to view a wider range of the plotted data.

**Pan:** Move the visible plot area to inspect another time interval or value range.

**Reset axes:** Restore the plot to its original view after zooming or panning.

**Hover information:** Move the pointer over a curve to view the corresponding data values, where supported by the plot.

**5. Plot Legends**

The legend identifies the signals represented by the plotted curves. Each legend entry corresponds to a measured parameter. Where supported, clicking a legend entry shows or hides the corresponding signal, helping users focus on selected parameters and reduce visual clutter.

**6. Using the Results Page**

Use Previous Rank or Next Rank to move through the available ranks in sequence.

Open More Ranks and select a listed rank to jump directly to that result.

Review the voltage, current, power and frequency plots to understand the response over time.

Zoom into the time interval of interest to inspect the response in greater detail.

Use the legend, where supported, to isolate or compare individual signals.

Reset the plot axes to return to the original view.

Overall, the HTML results page combines rank-based navigation with interactive plots, making it easier to review simulation results and examine the behaviour of electrical parameters during the simulation.
