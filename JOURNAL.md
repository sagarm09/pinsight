# PinSight — Development Journal

**Project:** PinSight — Shared Spatial Vision  
**Developer:** Sagar Maheshwari  
**Repository:** https://github.com/sagarm09/pinsight

---

## Entry 01 — Project Concept and Initial Planning

**Stage:** Project planning

I started developing PinSight with the idea of creating a shared spatial vision system. The main concept is to allow one observer to select a point in a shared environment while another observer can see that selected point in their own interface.

My initial focus was on understanding how spatial references, shared markers and communication between users could work together.

**Progress:**
- Established the project concept.
- Defined the main use case.
- Planned the software-first development approach.

**Evidence:** Add an actual screenshot of the initial project interface.

---

## Entry 02 — Software Prototype Development

**Stage:** Software development

I began developing the software prototype using web technologies. The prototype uses Three.js to create an interactive 3D environment.

I also explored ways for multiple browser sessions to exchange selected spatial markers. BroadcastChannel provides local browser communication, while Supabase Realtime is an optional approach for communication across devices.

**Progress:**
- Developed an interactive 3D environment.
- Implemented a shared-marker communication approach.
- Started developing the simulation interface.

**Evidence:** Add an actual screenshot of the running 3D prototype.

---

## Entry 03 — Simulation and Research

**Stage:** Simulation development

I worked on the Simulation Lab to explore how spatial markers and uncertainty could be represented in a simulated environment.

The current simulation uses synthetic values for demonstration and experimentation. These results should not be considered real-world sensor measurements or validated hardware performance.

**Progress:**
- Developed simulation features.
- Explored uncertainty representation.
- Planned future research and testing.

**Evidence:** Add an actual screenshot of the Simulation Lab.

---

## Entry 04 — Hardware Planning and BOM

**Stage:** Hardware research

After developing the software concept, I started planning the hardware architecture.

I prepared an initial proposed Bill of Materials containing an ESP32-S3 development board, BNO085 orientation sensor, OLED display, breadboard and jumper wires.

No components have been purchased yet. The listed prices are preliminary estimates and require further supplier and compatibility verification.

**Progress:**
- Prepared the proposed BOM.
- Identified potential hardware modules.
- Started planning a modular, breadboard-based prototype.
- Decided not to design a custom PCB for the initial prototype.

**Evidence:** Add a screenshot of the committed BOM.csv file.

---

## Entry 05 — Next Development Goals

**Stage:** Planned work

The next stage is to connect the software architecture with a realistic hardware design.

**Planned work:**
- Finalize hardware component selection.
- Develop a wiring and connection diagram.
- Explore enclosure design and mechanical CAD.
- Investigate orientation data integration.
- Develop and test a physical prototype.
- Document actual experiments and observations.

These are future goals, not completed achievements.

---

## Development Philosophy

PinSight is being developed as a learning-driven engineering project. I am a beginner in several areas of hardware and mechanical design, and I intend to learn these skills through research, experimentation and practical development.

The goal is to build a working prototype gradually, document genuine progress and improve the design through testing.
