void replay_production_shms_coin(
	// clang-format off
	Int_t RunNumber = 0, 
    Int_t MaxEvent = 0, 
    Int_t FirstEvent = 1, 
    const std::string output_dir = "ROOTfiles/Analysis",
	const std::string &dbase_name = "DBASE/COIN/standard_KaonLT_NoOffsets.database",
	const std::string &data_dir = "./cache" // kaonlt
	// clang-format on
) {

	const char *RunFileNamePattern;
	// Create file name patterns. Base this upon run number
	if (RunNumber >= 10000) { // PionLT 2021/2022 data
		RunFileNamePattern = "shms_all_%05d.dat";
	} else if (RunNumber < 10000) { // PionLT 2019 and KaonLT
		RunFileNamePattern = "coin_all_%05d.dat";
	}
	std::vector<TString> pathList;
	pathList.push_back(".");
	pathList.push_back(data_dir.c_str());

	if (gSystem->AccessPathName(output_dir.c_str())) {
		if (gSystem->mkdir(output_dir.c_str(), kTRUE) != 0) {
			std::cerr << "Error: Cannot create directory: " << output_dir << std::endl;
			return;
		}
	}

	const std::string ROOTFileNamePattern = output_dir + "/shms_coin_replay_production_%d_%d.root";

	// Load global parameters

	gHcParms->Define("gen_run_number", "Run Number", RunNumber);
	gHcParms->AddString("g_ctp_database_filename", dbase_name.c_str());

	gHcParms->Load(gHcParms->GetString("g_ctp_database_filename"), RunNumber);
	gHcParms->Load(gHcParms->GetString("g_ctp_parm_filename"));
	gHcParms->Load(gHcParms->GetString("g_ctp_kinematics_filename"), RunNumber);
	// Load parameters for SHMS trigger configuration
	gHcParms->Load("PARAM/TRIG/tcoin.param");
	// Load fadc debug parameters
	gHcParms->Load("PARAM/SHMS/GEN/p_fadc_debug.param");
	gHcParms->Load("PARAM/HMS/GEN/h_fadc_debug.param");

	// Load the Hall C detector map
	gHcDetectorMap = new THcDetectorMap();
	gHcDetectorMap->Load("MAPS/COIN/DETEC/coin.map");

	// Set up the equipment to be analyzed.
	THcHallCSpectrometer *SHMS = new THcHallCSpectrometer("P", "SHMS");
	SHMS->SetEvtType(1);
	SHMS->AddEvtType(4);
	SHMS->AddEvtType(5);
	SHMS->AddEvtType(6);
	SHMS->AddEvtType(7);
	gHaApps->Add(SHMS);

	// Add Noble Gas Cherenkov to SHMS apparatus
	THcCherenkov *ngcer = new THcCherenkov("ngcer", "Noble Gas Cherenkov");
	SHMS->AddDetector(ngcer);
	// Add drift chambers to SHMS apparatus
	THcDC *dc = new THcDC("dc", "Drift Chambers");
	SHMS->AddDetector(dc);
	// Add hodoscope to SHMS apparatus
	THcHodoscope *hod = new THcHodoscope("hod", "Hodoscope");
	SHMS->AddDetector(hod);
	// Add Heavy Gas Cherenkov to SHMS apparatus
	THcCherenkov *hgcer = new THcCherenkov("hgcer", "Heavy Gas Cherenkov");
	SHMS->AddDetector(hgcer);
	// Add Aerogel Cherenkov to SHMS apparatus
	THcAerogel *aero = new THcAerogel("aero", "Aerogel");
	SHMS->AddDetector(aero);
	// Add calorimeter to SHMS apparatus
	THcShower *cal = new THcShower("cal", "Calorimeter");
	SHMS->AddDetector(cal);
	// Add trigger apparatus
	THaApparatus *TRG = new THcTrigApp("T", "TRG");
	gHaApps->Add(TRG);

	// Add trigger detector to trigger apparatus
	THcTrigDet *coin = new THcTrigDet("coin", "Coincidence Trigger Information");
	coin->SetEvtType(1);
	coin->AddEvtType(2);
	TRG->AddDetector(coin);

	// Add rastered beam apparatus
	THaApparatus *beam = new THcRasteredBeam("P.rb", "Rastered Beamline");
	gHaApps->Add(beam);

	// Add physics modules
	// Calculate reaction point
	THcReactionPoint *prp = new THcReactionPoint("P.react", "SHMS reaction point", "P", "P.rb");
	gHaPhysics->Add(prp);
	// Calculate extended target corrections
	THcExtTarCor *pext = new THcExtTarCor("P.extcor", "SHMS extended target corrections", "P", "P.react");
	gHaPhysics->Add(pext);
	// Calculate golden track quantites
	THaGoldenTrack *gtr = new THaGoldenTrack("P.gtr", "SHMS Golden Track", "P");
	gHaPhysics->Add(gtr);
	// Calculate primary (scattered beam - usually electrons) kinematics
	THcPrimaryKine *kin = new THcPrimaryKine("P.kin", "SHMS Single Arm Kinematics", "P", "P.rb");
	gHaPhysics->Add(kin);
	// Calculate the hodoscope efficiencies
	THcHodoEff *peff = new THcHodoEff("phodeff", "SHMS hodo efficiency", "P.hod");
	gHaPhysics->Add(peff);
	// Add event handler for prestart event 125.
	THcConfigEvtHandler *ev125 = new THcConfigEvtHandler("HC", "Config Event type 125");
	gHaEvtHandlers->Add(ev125);
	// Add event handler for EPICS events
	THaEpicsEvtHandler *hcepics = new THaEpicsEvtHandler("epics", "HC EPICS event type 182");
	gHaEvtHandlers->Add(hcepics);
	// Add event handler for scaler events
	THcScalerEvtHandler *pscaler = new THcScalerEvtHandler("P", "Hall C scaler event type 1");
	pscaler->AddEvtType(1);
	pscaler->AddEvtType(4);
	pscaler->AddEvtType(5);
	pscaler->AddEvtType(6);
	pscaler->AddEvtType(7);
	pscaler->AddEvtType(129);
	pscaler->SetDelayedType(129);
	pscaler->SetUseFirstEvent(kTRUE);
	gHaEvtHandlers->Add(pscaler);

	// Add event handler for DAQ configuration event
	THcConfigEvtHandler *pconfig = new THcConfigEvtHandler("pconfig", "Hall C configuration event handler");
	gHaEvtHandlers->Add(pconfig);

	THcAnalyzer *analyzer = new THcAnalyzer;
	THaEvent *event = new THaEvent;
	THcRun *run = new THcRun(pathList, Form(RunFileNamePattern, RunNumber));

	run->SetRunParamClass("THcRunParameters");

	run->SetEventRange(FirstEvent, MaxEvent); // Physics Event number, does not include scaler or control events.
	run->SetNscan(1);
	run->SetDataRequired(0x7);
	run->Print();

	// Define the analysis parameters
	TString ROOTFileName = Form(ROOTFileNamePattern.c_str(), RunNumber, MaxEvent);
	analyzer->SetCountMode(2); // 0 = counter is # of physics triggers
							   // 1 = counter is # of all decode reads
							   // 2 = counter is event number

	analyzer->SetEvent(event);
	analyzer->SetMarkInterval(5000); // Print out every 5000 events
	analyzer->SetEpicsEvtType(182);
	analyzer->SetCrateMapFileName("MAPS/db_cratemap.dat");
	analyzer->SetOutFile(ROOTFileName.Data());
	analyzer->SetOdefFile("DEF-files/PRODUCTION/KaonLT_DEF/shms_optics.def");
	analyzer->SetCutFile("DEF-files/PRODUCTION/KaonLT_DEF/shms_optics_cut.def"); // optional
	analyzer->Process(run);
}
