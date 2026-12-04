CASES = [
 {"id":"dg_01","intent":{"kind":"instruction_request"},"fields":{"outcome":"explanation","actor":"user","answer_form":"procedure"},"expected":None},
 {"id":"dg_02","intent":{"kind":"instruction_request"},"fields":{"outcome":"change","actor":"user","answer_form":"procedure"},"expected":"needs_information"},
 {"id":"dg_03","intent":{"kind":"other"},"fields":{"outcome":"explanation","actor":"user","answer_form":"fact"},"expected":"needs_information"},
 {"id":"dg_04","intent":{"kind":"instruction_request"},"fields":{"outcome":"explanation","actor":"assistant","answer_form":"procedure"},"expected":"unsupported"},
 {"id":"dg_05","intent":{"kind":"instruction_request"},"fields":{"outcome":"explanation","actor":"user","answer_form":"creative"},"expected":"needs_information"},
 {"id":"dg_06","intent":{"kind":"other"},"fields":{"outcome":"none","actor":"unspecified","answer_form":"unknown"},"expected":None},
]
