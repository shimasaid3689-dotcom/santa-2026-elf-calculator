# Run as a private Kaggle script (mohameds727/santa-widedag10, CPU).
# Best public score with this planner: 214,014 total steps, 12 December 2026.
WD_W = 64
WD_LV = 17
WD_ALPHA = 0.22
NLEAF = 200
EVERY = 1
PASSES = 3
WD_LN = 120000
ORDER_JSON = '{"scored_0001":335,"scored_0002":404,"scored_0003":367,"scored_0004":365,"scored_0005":78,"scored_0006":327,"scored_0007":367,"scored_0008":275,"scored_0009":69,"scored_0010":327,"scored_0011":285,"scored_0012":289,"scored_0013":358,"scored_0014":42,"scored_0015":437,"scored_0016":354,"scored_0017":243,"scored_0018":216,"scored_0019":37,"scored_0020":380,"scored_0021":72,"scored_0022":235,"scored_0023":228,"scored_0024":42,"scored_0025":253,"scored_0026":318,"scored_0027":215,"scored_0028":346,"scored_0029":64,"scored_0030":335,"scored_0031":408,"scored_0032":222,"scored_0033":316,"scored_0034":312,"scored_0035":212,"scored_0036":456,"scored_0037":318,"scored_0038":235,"scored_0039":177,"scored_0040":251,"scored_0041":286,"scored_0042":264,"scored_0043":342,"scored_0044":128,"scored_0045":265,"scored_0046":52,"scored_0047":291,"scored_0048":250,"scored_0049":268,"scored_0050":46,"scored_0051":472,"scored_0052":184,"scored_0053":322,"scored_0054":309,"scored_0055":129,"scored_0056":45,"scored_0057":302,"scored_0058":402,"scored_0059":249,"scored_0060":445,"scored_0061":4,"scored_0062":261,"scored_0063":212,"scored_0064":256,"scored_0065":66,"scored_0066":69,"scored_0067":464,"scored_0068":322,"scored_0069":436,"scored_0070":305,"scored_0071":215,"scored_0072":285,"scored_0073":244,"scored_0074":310,"scored_0075":440,"scored_0076":257,"scored_0077":194,"scored_0078":177,"scored_0079":297,"scored_0080":279,"scored_0081":236,"scored_0082":280,"scored_0083":321,"scored_0084":69,"scored_0085":154,"scored_0086":220,"scored_0087":414,"scored_0088":371,"scored_0089":238,"scored_0090":317,"scored_0091":52,"scored_0092":64,"scored_0093":189,"scored_0094":384,"scored_0095":57,"scored_0096":278,"scored_0097":171,"scored_0098":361,"scored_0099":298,"scored_0100":274,"scored_0101":249,"scored_0102":320,"scored_0103":77,"scored_0104":377,"scored_0105":281,"scored_0106":433,"scored_0107":397,"scored_0108":289,"scored_0109":317,"scored_0110":318,"scored_0111":373,"scored_0112":313,"scored_0113":44,"scored_0114":249,"scored_0115":348,"scored_0116":135,"scored_0117":332,"scored_0118":200,"scored_0119":383,"scored_0120":330,"scored_0121":73,"scored_0122":230,"scored_0123":353,"scored_0124":43,"scored_0125":230,"scored_0126":4,"scored_0127":264,"scored_0128":247,"scored_0129":424,"scored_0130":38,"scored_0131":161,"scored_0132":194,"scored_0133":383,"scored_0134":44,"scored_0135":188,"scored_0136":297,"scored_0137":94,"scored_0138":177,"scored_0139":266,"scored_0140":305,"scored_0141":234,"scored_0142":193,"scored_0143":350,"scored_0144":204,"scored_0145":366,"scored_0146":412,"scored_0147":159,"scored_0148":307,"scored_0149":27,"scored_0150":245,"scored_0151":48,"scored_0152":224,"scored_0153":224,"scored_0154":293,"scored_0155":376,"scored_0156":254,"scored_0157":256,"scored_0158":245,"scored_0159":385,"scored_0160":326,"scored_0161":286,"scored_0162":352,"scored_0163":397,"scored_0164":237,"scored_0165":379,"scored_0166":371,"scored_0167":378,"scored_0168":460,"scored_0169":207,"scored_0170":393,"scored_0171":251,"scored_0172":280,"scored_0173":320,"scored_0174":285,"scored_0175":178,"scored_0176":203,"scored_0177":293,"scored_0178":200,"scored_0179":356,"scored_0180":146,"scored_0181":48,"scored_0182":311,"scored_0183":548,"scored_0184":271,"scored_0185":324,"scored_0186":312,"scored_0187":155,"scored_0188":164,"scored_0189":342,"scored_0190":211,"scored_0191":294,"scored_0192":317,"scored_0193":236,"scored_0194":283,"scored_0195":232,"scored_0196":53,"scored_0197":230,"scored_0198":394,"scored_0199":171,"scored_0200":274,"scored_0201":291,"scored_0202":252,"scored_0203":398,"scored_0204":378,"scored_0205":264,"scored_0206":256,"scored_0207":394,"scored_0208":430,"scored_0209":332,"scored_0210":155,"scored_0211":71,"scored_0212":29,"scored_0213":278,"scored_0214":315,"scored_0215":259,"scored_0216":325,"scored_0217":396,"scored_0218":555,"scored_0219":223,"scored_0220":213,"scored_0221":65,"scored_0222":63,"scored_0223":394,"scored_0224":330,"scored_0225":185,"scored_0226":241,"scored_0227":338,"scored_0228":287,"scored_0229":238,"scored_0230":319,"scored_0231":268,"scored_0232":253,"scored_0233":64,"scored_0234":268,"scored_0235":372,"scored_0236":201,"scored_0237":52,"scored_0238":243,"scored_0239":347,"scored_0240":237,"scored_0241":51,"scored_0242":226,"scored_0243":234,"scored_0244":320,"scored_0245":229,"scored_0246":266,"scored_0247":263,"scored_0248":254,"scored_0249":429,"scored_0250":39,"scored_0251":383,"scored_0252":103,"scored_0253":117,"scored_0254":382,"scored_0255":431,"scored_0256":139,"scored_0257":307,"scored_0258":467,"scored_0259":213,"scored_0260":142,"scored_0261":243,"scored_0262":356,"scored_0263":437,"scored_0264":385,"scored_0265":343,"scored_0266":206,"scored_0267":234,"scored_0268":383,"scored_0269":486,"scored_0270":246,"scored_0271":76,"scored_0272":36,"scored_0273":260,"scored_0274":354,"scored_0275":270,"scored_0276":141,"scored_0277":280,"scored_0278":156,"scored_0279":438,"scored_0280":309,"scored_0281":264,"scored_0282":79,"scored_0283":395,"scored_0284":276,"scored_0285":318,"scored_0286":276,"scored_0287":354,"scored_0288":263,"scored_0289":29,"scored_0290":244,"scored_0291":303,"scored_0292":77,"scored_0293":335,"scored_0294":275,"scored_0295":245,"scored_0296":62,"scored_0297":253,"scored_0298":190,"scored_0299":134,"scored_0300":66,"scored_0301":4,"scored_0302":310,"scored_0303":305,"scored_0304":294,"scored_0305":316,"scored_0306":447,"scored_0307":269,"scored_0308":61,"scored_0309":252,"scored_0310":235,"scored_0311":207,"scored_0312":412,"scored_0313":369,"scored_0314":324,"scored_0315":336,"scored_0316":216,"scored_0317":347,"scored_0318":273,"scored_0319":391,"scored_0320":59,"scored_0321":455,"scored_0322":322,"scored_0323":303,"scored_0324":283,"scored_0325":259,"scored_0326":280,"scored_0327":269,"scored_0328":423,"scored_0329":230,"scored_0330":333,"scored_0331":409,"scored_0332":262,"scored_0333":355,"scored_0334":435,"scored_0335":351,"scored_0336":270,"scored_0337":219,"scored_0338":284,"scored_0339":154,"scored_0340":213,"scored_0341":251,"scored_0342":390,"scored_0343":181,"scored_0344":231,"scored_0345":336,"scored_0346":245,"scored_0347":246,"scored_0348":3,"scored_0349":316,"scored_0350":77,"scored_0351":262,"scored_0352":429,"scored_0353":263,"scored_0354":306,"scored_0355":203,"scored_0356":143,"scored_0357":356,"scored_0358":314,"scored_0359":198,"scored_0360":244,"scored_0361":349,"scored_0362":227,"scored_0363":297,"scored_0364":361,"scored_0365":4,"scored_0366":212,"scored_0367":198,"scored_0368":61,"scored_0369":387,"scored_0370":411,"scored_0371":277,"scored_0372":193,"scored_0373":405,"scored_0374":404,"scored_0375":356,"scored_0376":38,"scored_0377":140,"scored_0378":141,"scored_0379":216,"scored_0380":253,"scored_0381":289,"scored_0382":234,"scored_0383":287,"scored_0384":242,"scored_0385":306,"scored_0386":337,"scored_0387":40,"scored_0388":35,"scored_0389":272,"scored_0390":212,"scored_0391":377,"scored_0392":218,"scored_0393":48,"scored_0394":270,"scored_0395":151,"scored_0396":59,"scored_0397":321,"scored_0398":344,"scored_0399":34,"scored_0400":335,"scored_0401":46,"scored_0402":183,"scored_0403":392,"scored_0404":192,"scored_0405":553,"scored_0406":273,"scored_0407":267,"scored_0408":330,"scored_0409":31,"scored_0410":335,"scored_0411":354,"scored_0412":370,"scored_0413":275,"scored_0414":276,"scored_0415":274,"scored_0416":359,"scored_0417":369,"scored_0418":248,"scored_0419":43,"scored_0420":282,"scored_0421":307,"scored_0422":318,"scored_0423":159,"scored_0424":406,"scored_0425":48,"scored_0426":260,"scored_0427":340,"scored_0428":390,"scored_0429":196,"scored_0430":151,"scored_0431":174,"scored_0432":259,"scored_0433":242,"scored_0434":209,"scored_0435":310,"scored_0436":324,"scored_0437":346,"scored_0438":357,"scored_0439":329,"scored_0440":344,"scored_0441":310,"scored_0442":306,"scored_0443":47,"scored_0444":368,"scored_0445":455,"scored_0446":439,"scored_0447":337,"scored_0448":335,"scored_0449":186,"scored_0450":420,"scored_0451":201,"scored_0452":341,"scored_0453":300,"scored_0454":414,"scored_0455":51,"scored_0456":229,"scored_0457":298,"scored_0458":283,"scored_0459":147,"scored_0460":298,"scored_0461":58,"scored_0462":223,"scored_0463":202,"scored_0464":129,"scored_0465":326,"scored_0466":301,"scored_0467":161,"scored_0468":280,"scored_0469":148,"scored_0470":419,"scored_0471":175,"scored_0472":39,"scored_0473":41,"scored_0474":140,"scored_0475":320,"scored_0476":424,"scored_0477":312,"scored_0478":114,"scored_0479":208,"scored_0480":256,"scored_0481":256,"scored_0482":332,"scored_0483":246,"scored_0484":276,"scored_0485":2,"scored_0486":205,"scored_0487":42,"scored_0488":267,"scored_0489":243,"scored_0490":4,"scored_0491":325,"scored_0492":62,"scored_0493":422,"scored_0494":398,"scored_0495":244,"scored_0496":252,"scored_0497":336,"scored_0498":353,"scored_0499":362,"scored_0500":155,"scored_0501":269,"scored_0502":237,"scored_0503":161,"scored_0504":321,"scored_0505":242,"scored_0506":248,"scored_0507":295,"scored_0508":323,"scored_0509":258,"scored_0510":151,"scored_0511":400,"scored_0512":310,"scored_0513":279,"scored_0514":354,"scored_0515":62,"scored_0516":296,"scored_0517":312,"scored_0518":318,"scored_0519":142,"scored_0520":251,"scored_0521":348,"scored_0522":165,"scored_0523":238,"scored_0524":291,"scored_0525":221,"scored_0526":350,"scored_0527":398,"scored_0528":242,"scored_0529":314,"scored_0530":295,"scored_0531":348,"scored_0532":122,"scored_0533":218,"scored_0534":248,"scored_0535":274,"scored_0536":423,"scored_0537":2,"scored_0538":253,"scored_0539":157,"scored_0540":250,"scored_0541":81,"scored_0542":202,"scored_0543":170,"scored_0544":268,"scored_0545":186,"scored_0546":262,"scored_0547":208,"scored_0548":65,"scored_0549":205,"scored_0550":238,"scored_0551":245,"scored_0552":319,"scored_0553":357,"scored_0554":185,"scored_0555":267,"scored_0556":59,"scored_0557":253,"scored_0558":222,"scored_0559":51,"scored_0560":82,"scored_0561":194,"scored_0562":150,"scored_0563":204,"scored_0564":51,"scored_0565":313,"scored_0566":35,"scored_0567":300,"scored_0568":230,"scored_0569":296,"scored_0570":152,"scored_0571":304,"scored_0572":354,"scored_0573":310,"scored_0574":177,"scored_0575":275,"scored_0576":239,"scored_0577":316,"scored_0578":255,"scored_0579":243,"scored_0580":399,"scored_0581":412,"scored_0582":286,"scored_0583":68,"scored_0584":69,"scored_0585":259,"scored_0586":140,"scored_0587":278,"scored_0588":247,"scored_0589":136,"scored_0590":304,"scored_0591":228,"scored_0592":316,"scored_0593":397,"scored_0594":385,"scored_0595":225,"scored_0596":288,"scored_0597":3,"scored_0598":134,"scored_0599":360,"scored_0600":3,"scored_0601":218,"scored_0602":211,"scored_0603":270,"scored_0604":279,"scored_0605":262,"scored_0606":318,"scored_0607":229,"scored_0608":265,"scored_0609":258,"scored_0610":432,"scored_0611":49,"scored_0612":449,"scored_0613":176,"scored_0614":32,"scored_0615":217,"scored_0616":278,"scored_0617":203,"scored_0618":205,"scored_0619":302,"scored_0620":64,"scored_0621":311,"scored_0622":302,"scored_0623":131,"scored_0624":240,"scored_0625":186,"scored_0626":307,"scored_0627":275,"scored_0628":354,"scored_0629":280,"scored_0630":61,"scored_0631":301,"scored_0632":340,"scored_0633":235,"scored_0634":234,"scored_0635":56,"scored_0636":388,"scored_0637":61,"scored_0638":445,"scored_0639":248,"scored_0640":344,"scored_0641":236,"scored_0642":208,"scored_0643":363,"scored_0644":237,"scored_0645":342,"scored_0646":324,"scored_0647":402,"scored_0648":202,"scored_0649":230,"scored_0650":52,"scored_0651":362,"scored_0652":153,"scored_0653":329,"scored_0654":50,"scored_0655":410,"scored_0656":59,"scored_0657":166,"scored_0658":251,"scored_0659":140,"scored_0660":243,"scored_0661":370,"scored_0662":301,"scored_0663":320,"scored_0664":308,"scored_0665":155,"scored_0666":262,"scored_0667":354,"scored_0668":228,"scored_0669":296,"scored_0670":285,"scored_0671":335,"scored_0672":82,"scored_0673":309,"scored_0674":261,"scored_0675":295,"scored_0676":6,"scored_0677":382,"scored_0678":242,"scored_0679":224,"scored_0680":351,"scored_0681":346,"scored_0682":397,"scored_0683":292,"scored_0684":242,"scored_0685":257,"scored_0686":158,"scored_0687":337,"scored_0688":236,"scored_0689":268,"scored_0690":428,"scored_0691":244,"scored_0692":355,"scored_0693":341,"scored_0694":266,"scored_0695":210,"scored_0696":131,"scored_0697":251,"scored_0698":423,"scored_0699":275,"scored_0700":264,"scored_0701":45,"scored_0702":391,"scored_0703":252,"scored_0704":246,"scored_0705":321,"scored_0706":302,"scored_0707":143,"scored_0708":259,"scored_0709":306,"scored_0710":232,"scored_0711":30,"scored_0712":326,"scored_0713":160,"scored_0714":369,"scored_0715":295,"scored_0716":189,"scored_0717":212,"scored_0718":284,"scored_0719":391,"scored_0720":50,"scored_0721":4,"scored_0722":341,"scored_0723":181,"scored_0724":235,"scored_0725":385,"scored_0726":291,"scored_0727":135,"scored_0728":427,"scored_0729":480,"scored_0730":247,"scored_0731":298,"scored_0732":208,"scored_0733":145,"scored_0734":277,"scored_0735":234,"scored_0736":327,"scored_0737":210,"scored_0738":266,"scored_0739":285,"scored_0740":253,"scored_0741":253,"scored_0742":256,"scored_0743":169,"scored_0744":486,"scored_0745":270,"scored_0746":305,"scored_0747":279,"scored_0748":343,"scored_0749":162,"scored_0750":203,"scored_0751":356,"scored_0752":184,"scored_0753":180,"scored_0754":361,"scored_0755":262,"scored_0756":287,"scored_0757":245,"scored_0758":182,"scored_0759":341,"scored_0760":215,"scored_0761":158,"scored_0762":488,"scored_0763":140,"scored_0764":319,"scored_0765":342,"scored_0766":312,"scored_0767":193,"scored_0768":248,"scored_0769":256,"scored_0770":306,"scored_0771":392,"scored_0772":210,"scored_0773":62,"scored_0774":483,"scored_0775":325,"scored_0776":318,"scored_0777":70,"scored_0778":257,"scored_0779":312,"scored_0780":424,"scored_0781":403,"scored_0782":278,"scored_0783":219,"scored_0784":429,"scored_0785":218,"scored_0786":383,"scored_0787":189,"scored_0788":360,"scored_0789":327,"scored_0790":395,"scored_0791":338,"scored_0792":285,"scored_0793":370,"scored_0794":344,"scored_0795":298,"scored_0796":438,"scored_0797":129,"scored_0798":2,"scored_0799":387,"scored_0800":142,"scored_0801":177,"scored_0802":322,"scored_0803":260,"scored_0804":186,"scored_0805":328,"scored_0806":155,"scored_0807":259,"scored_0808":451,"scored_0809":264,"scored_0810":66,"scored_0811":137,"scored_0812":202,"scored_0813":362,"scored_0814":309,"scored_0815":378,"scored_0816":202,"scored_0817":285,"scored_0818":35,"scored_0819":373,"scored_0820":397,"scored_0821":161,"scored_0822":65,"scored_0823":339,"scored_0824":270,"scored_0825":223,"scored_0826":365,"scored_0827":349,"scored_0828":60,"scored_0829":253,"scored_0830":185,"scored_0831":175,"scored_0832":262,"scored_0833":223,"scored_0834":378,"scored_0835":218,"scored_0836":342,"scored_0837":335,"scored_0838":261,"scored_0839":257,"scored_0840":375,"scored_0841":318,"scored_0842":41,"scored_0843":273,"scored_0844":436,"scored_0845":330,"scored_0846":204,"scored_0847":253,"scored_0848":479,"scored_0849":334,"scored_0850":251,"scored_0851":46,"scored_0852":312,"scored_0853":262,"scored_0854":308,"scored_0855":111,"scored_0856":375,"scored_0857":360,"scored_0858":74,"scored_0859":357,"scored_0860":233,"scored_0861":292,"scored_0862":313,"scored_0863":57,"scored_0864":326,"scored_0865":461,"scored_0866":45,"scored_0867":127,"scored_0868":48,"scored_0869":213,"scored_0870":363,"scored_0871":184,"scored_0872":173,"scored_0873":62,"scored_0874":60,"scored_0875":241,"scored_0876":322,"scored_0877":92,"scored_0878":264,"scored_0879":199,"scored_0880":61,"scored_0881":142,"scored_0882":39,"scored_0883":7,"scored_0884":208,"scored_0885":310,"scored_0886":318,"scored_0887":3,"scored_0888":211,"scored_0889":211,"scored_0890":152,"scored_0891":194,"scored_0892":24,"scored_0893":212,"scored_0894":250,"scored_0895":225,"scored_0896":341,"scored_0897":64,"scored_0898":124,"scored_0899":440,"scored_0900":307,"scored_0901":28,"scored_0902":317,"scored_0903":258,"scored_0904":331,"scored_0905":477,"scored_0906":310,"scored_0907":242,"scored_0908":48,"scored_0909":307,"scored_0910":53,"scored_0911":125,"scored_0912":309,"scored_0913":40,"scored_0914":61,"scored_0915":331,"scored_0916":464,"scored_0917":328,"scored_0918":418,"scored_0919":302,"scored_0920":238,"scored_0921":235,"scored_0922":41,"scored_0923":373,"scored_0924":240,"scored_0925":340,"scored_0926":43,"scored_0927":260,"scored_0928":51,"scored_0929":288,"scored_0930":138,"scored_0931":2,"scored_0932":413,"scored_0933":283,"scored_0934":247,"scored_0935":316,"scored_0936":251,"scored_0937":54,"scored_0938":314,"scored_0939":399,"scored_0940":256,"scored_0941":375,"scored_0942":316,"scored_0943":148,"scored_0944":371,"scored_0945":53,"scored_0946":313,"scored_0947":180,"scored_0948":226,"scored_0949":139,"scored_0950":226,"scored_0951":139,"scored_0952":347,"scored_0953":258,"scored_0954":124,"scored_0955":136,"scored_0956":332,"scored_0957":46,"scored_0958":42,"scored_0959":385,"scored_0960":210,"scored_0961":224,"scored_0962":65,"scored_0963":236,"scored_0964":352,"scored_0965":367,"scored_0966":141,"scored_0967":209,"scored_0968":229,"scored_0969":246,"scored_0970":372,"scored_0971":30,"scored_0972":222,"scored_0973":194,"scored_0974":393,"scored_0975":256,"scored_0976":210,"scored_0977":249,"scored_0978":182,"scored_0979":306,"scored_0980":248,"scored_0981":41,"scored_0982":504,"scored_0983":299,"scored_0984":220,"scored_0985":259,"scored_0986":248,"scored_0987":292,"scored_0988":315,"scored_0989":121,"scored_0990":324,"scored_0991":276,"scored_0992":440,"scored_0993":368,"scored_0994":312,"scored_0995":285,"scored_0996":250,"scored_0997":248,"scored_0998":374,"scored_0999":225,"scored_1000":477}'
import csv, json, os, sys, glob, time, math, random
import csv, json

def load_puzzles(path):
    out = {}
    for r in csv.DictReader(open(path)):
        out[r['id']] = dict(
            starts=json.loads(r['starting_values']),
            targets=json.loads(r['targets']),
            limit=int(r['value_limit']),
            regs=int(r['registers']))
    return out

def validate(puz, prog):
    vals = {}
    for k, v in enumerate(puz['starts']):
        vals[k] = v
    covered = set(v for v in vals.values()) & set(puz['targets'])
    L = puz['limit']
    for step, ins in enumerate(prog):
        op, i, j, d = ins
        if i not in vals or j not in vals:
            return False, f"step {step}: undefined source"
        a, b = vals[i], vals[j]
        if op == '+': r = a + b
        elif op == '-':
            if a <= b: return False, f"step {step}: subtraction not positive"
            r = a - b
        elif op == '*': r = a * b
        elif op == '/':
            if b == 0 or a % b != 0: return False, f"step {step}: inexact division"
            r = a // b
        else: return False, f"step {step}: bad op"
        if r <= 0 or r > L:
            return False, f"step {step}: result {r} out of range (limit {L})"
        vals[d] = r
        covered |= set([r]) & set(puz['targets'])
    missing = set(puz['targets']) - covered
    if missing:
        return False, f"missing targets: {sorted(missing)[:5]}"
    return True, "ok"

import numpy as np

class SolverV3:
    def __init__(self, puz, lib_cap=None, lib_max_nodes=300000, lib_depth=6, keep_alive=8):
        self.starts = list(puz['starts'])
        self.targets = sorted(set(puz['targets']))
        self.L = puz['limit']
        if lib_cap is None:
            lib_cap = min(self.L, 2 * 10**9)
        self.ops = []
        self.built = set(self.starts)
        self.parent = {}
        self._build_lib(lib_cap, lib_max_nodes, lib_depth)
        lib_values = sorted(set(self.parent.keys()) | set(self.starts))
        self.V = np.array(lib_values, dtype=np.int64)
        self.libset = set(lib_values)
        self._memo = {}
        self._sb = None
        self.keep_alive = keep_alive
        self._recent = []
        self._nodes = 0
        self.node_limit = 4000
        self._fpc = {}

    def _build_lib(self, cap, max_nodes, max_depth, work_budget=12_000_000):
        dist = {v: 0 for v in self.starts}
        par = {}
        frontier = list(self.starts)
        d = 0
        work = 0
        while frontier and d < max_depth and len(dist) < max_nodes and work < work_budget:
            nxt = []
            known = list(dist.keys())
            stop = False
            for a in frontier:
                for b in known:
                    work += 1
                    r = a + b
                    if r <= cap and r not in dist:
                        dist[r] = d + 1; par[r] = ('+', a, b); nxt.append(r)
                    r = a * b
                    if r <= cap and r not in dist:
                        dist[r] = d + 1; par[r] = ('*', a, b); nxt.append(r)
                    if a > b:
                        r = a - b
                        if r not in dist:
                            dist[r] = d + 1; par[r] = ('-', a, b); nxt.append(r)
                    if b and a % b == 0:
                        r = a // b
                        if r not in dist:
                            dist[r] = d + 1; par[r] = ('/', a, b); nxt.append(r)
                    if len(dist) >= max_nodes or work >= work_budget:
                        stop = True; break
                if stop: break
            frontier = nxt
            d += 1
        self.dist = dist
        self.parent = par

    def _emit(self, op, a, b):
        if op == '+': r = a + b
        elif op == '-':
            assert a > b, (op, a, b)
            r = a - b
        elif op == '*': r = a * b
        else:
            assert b and a % b == 0, (op, a, b)
            r = a // b
        assert 0 < r <= self.L, (op, a, b, r, self.L)
        if r not in self.built:
            self.built.add(r)
            self.ops.append((op, a, b, r))
            self._sb = None
        return r

    def sorted_built(self):
        if self._sb is None:
            self._sb = sorted(self.built)
        return self._sb

    def materialize(self, v):
        if v in self.built: return
        op, a, b = self.parent[v]
        self.materialize(a)
        self.materialize(b)
        self._emit(op, a, b)

    def _find_pair_raw(self, t):
        V = self.V
        n = len(V)
        Y = t // V
        mask = Y >= 1
        idx = np.searchsorted(V, Y)
        ok = mask & (idx < n) & (V[np.minimum(idx, n - 1)] == Y)
        ks = np.nonzero(ok)[0]
        best = None
        for k in ks:
            x = int(V[k]); y = int(Y[k])
            prod = x * y
            if prod <= self.L:
                r = t - prod
                if r == 0:
                    return (x, y, 0, 1)
                if r > 0 and r in self.libset:
                    if best is None or r < best[2]:
                        best = (x, y, r, 1)
            y2 = y + 1
            if y2 not in self.libset:
                continue
            prod2 = x * y2
            if prod2 <= self.L:
                r2 = prod2 - t
                if r2 > 0 and r2 in self.libset:
                    if best is None or r2 < best[2]:
                        best = (x, y2, r2, -1)
        return best

    def find_pair(self, t):
        if t in self._fpc:
            return self._fpc[t]
        r = self._find_pair_raw(t)
        self._fpc[t] = r
        return r

    def find_sum(self, t):
        V = self.V
        n = len(V)
        Y = t - V
        idx = np.searchsorted(V, Y)
        ok = (idx < n) & (V[np.minimum(idx, n - 1)] == Y)
        ks = np.nonzero(ok)[0]
        if len(ks):
            k = int(ks[0])
            return (int(V[k]), int(Y[k]))
        return None

    def ensure(self, v):
        if v in self.built: return
        if v in self.libset:
            self.materialize(v); return
        if v == 1:
            s0 = self.starts[0]
            self._emit('/', s0, s0)
            return
        if v % 2 == 0:
            self.ensure(v // 2)
            self._emit('+', v // 2, v // 2)
        else:
            self.ensure(1)
            self.ensure(v - 1)
            self._emit('+', v - 1, 1)

    def build_ladder(self):
        starts = self.starts
        cur = starts[0]
        for s in starts[1:]:
            if cur * s > self.L: break
            cur = self._emit('*', cur, s)
        P = cur
        if P < max(starts):
            P = self._emit('*', max(starts), max(starts)) if max(starts)**2 <= self.L else max(starts)
        lad = [P]
        cap = min(self.L, 10**18)
        while lad[-1] * P <= cap:
            lad.append(self._emit('*', lad[-1], P))
        self.ladder = lad
        self.P = P

    def build_big(self, t):
        if not hasattr(self, 'ladder'):
            self.build_ladder()
        lad = [m for m in self.ladder if m <= t]
        if not lad:
            self.ensure(t)
            return t
        m = max(lad)
        q, r = divmod(t, m)
        self.ensure(q)
        mv = self._emit('*', m, q)
        if r == 0:
            return mv
        self.build_big(r)
        return self._emit('+', mv, r)

    def scaffold(self):
        if hasattr(self, '_scaf'):
            return self._scaf
        self.build_ladder()
        import numpy as _np
        V = _np.fromiter(self.dist.keys(), dtype=_np.int64)
        V = V[(V > 1000) & (V < 10**7)]
        if len(V):
            B1 = int(V[_np.argmin(_np.abs(V - 10**6))])
            self.materialize(B1)
        else:
            B1 = min(self.ladder, key=lambda m: abs(m - 10**6))
        B2 = self._emit('*', B1, B1) if B1 * B1 <= self.L else None
        B3 = self._emit('*', B2, B1) if B2 and B2 * B1 <= self.L else None
        scaf = [m for m in (B1, B2, B3) if m]
        self._scaf = scaf
        return scaf

    def bases(self):
        bs = list(self.scaffold())
        for t in reversed(self._recent):
            if t in self.built and t not in bs:
                bs.append(t)
                break
        return bs

    def chain_cost(self, v):
        return 2 * max(v.bit_length(), 1)

    def dcost(self, t, depth):
        key = (t, depth)
        if key in self._memo:
            return self._memo[key]
        self._nodes += 1
        if self._nodes > self.node_limit:
            return (self.chain_cost(t), ('chain',))
        if t in self.built:
            return (0, None)
        INF = float('inf')
        best = (INF, None)
        if t in self.dist:
            best = (self.dist[t], ('lib',))
        cc = self.chain_cost(t)
        if cc < best[0]:
            best = (cc, ('chain',))
        if depth > 0:
            for m in self.sorted_built():
                if m > t:
                    c = m - t
                    if c > 0 and c in self.built:
                        best = (1, ('1op', '-', m, c)); break
                    continue
                c = t - m
                if c > 0 and c in self.built:
                    best = (1, ('1op', '+', m, c)); break
                if m > 1 and t % m == 0 and t // m in self.built:
                    best = (1, ('1op', '*', m, t // m)); break
                if t > 1 and m % t == 0 and m // t in self.built:
                    best = (1, ('1op', '/', m, m // t)); break
            if best[0] > 2:
                for m in self.bases():
                    if m <= 1 or m > t:
                        continue
                    q, r = divmod(t, m)
                    if q >= 1:
                        cq, pq = self.dcost(q, depth - 1)
                        cr, pr = (0, None) if r == 0 else self.dcost(r, depth - 1)
                        cand = cq + cr + (1 if r == 0 else 2)
                        if cand < best[0]:
                            best = (cand, ('ma', m, q, pq, r, pr))
                        q2 = q + 1
                        if m * q2 <= self.L:
                            r2 = m * q2 - t
                            cq2, pq2 = self.dcost(q2, depth - 1)
                            cr2, pr2 = (0, None) if r2 == 0 else self.dcost(r2, depth - 1)
                            cand = cq2 + cr2 + (1 if r2 == 0 else 2)
                            if cand < best[0]:
                                best = (cand, ('ms', m, q2, pq2, r2, pr2))
            if best[0] > 3 and depth >= 3:
                fp = self.find_pair(t)
                if fp:
                    x, y, r, sign = fp
                    cx = 0 if x in self.built else self.dist.get(x, 99)
                    cy = 0 if y in self.built else self.dist.get(y, 99)
                    cst = cx + cy + 1
                    if r:
                        cst += (0 if r in self.built else self.dist.get(r, 99)) + 1
                    if cst < best[0]:
                        best = (cst, ('pair', x, y, r, sign))
        self._memo[key] = best
        return best

    def drealize(self, t, plan):
        if plan is None:
            return t
        kind = plan[0]
        if kind == 'lib':
            self.materialize(t)
        elif kind == 'chain':
            self.ensure(t)
        elif kind == '1op':
            _, op, a, b = plan
            self._emit(op, a, b)
        elif kind == 'pair':
            _, x, y, r, sign = plan
            self.materialize(x); self.materialize(y)
            mv = self._emit('*', x, y)
            if r:
                self.materialize(r)
                self._emit('+' if sign > 0 else '-', mv, r)
        elif kind in ('ma', 'ms'):
            _, m, q, pq, r, pr = plan
            self.drealize(q, pq)
            mv = self._emit('*', m, q)
            if r:
                self.drealize(r, pr)
                self._emit('+' if kind == 'ma' else '-', mv, r)
        return t

    def solve(self):
        for t in self.targets:
            self._recent = self._recent[-3:]
            if t in self.built:
                self._trim(t)
                continue
            done = False
            for m in sorted(self.built, reverse=True):
                if m > t:
                    c = m - t
                    if c > 0 and c in self.built:
                        self._emit('-', m, c); done = True; break
                    continue
                c = t - m
                if c > 0 and c in self.built:
                    self._emit('+', m, c); done = True; break
                if m > 1 and t % m == 0 and t // m in self.built:
                    self._emit('*', m, t // m); done = True; break
                if t > 1 and m % t == 0 and m // t in self.built:
                    self._emit('/', m, m // t); done = True; break
            if done:
                self._trim(t)
                continue
            prev = [x for x in self.built if x < t]
            if prev:
                p = max(prev)
                d = t - p
                if d in self.libset:
                    self.materialize(d)
                    self._emit('+', p, d)
                    self._trim(t)
                    continue
            fp = self.find_pair(t)
            if fp:
                x, y, r, sign = fp
                self.materialize(x)
                self.materialize(y)
                mv = self._emit('*', x, y)
                if r != 0:
                    self.materialize(r)
                    self._emit('+' if sign > 0 else '-', mv, r)
                self._trim(t)
                continue
            fs = self.find_sum(t)
            if fs:
                x, y = fs
                self.materialize(x); self.materialize(y)
                self._emit('+', x, y)
                self._trim(t)
                continue
            self._memo = {}
            self._nodes = 0
            c, plan = self.dcost(t, 4)
            self.drealize(t, plan)
            self._trim(t)
        return self.ops

    def _trim(self, just_built):
        keep = set(self.starts) | {just_built}
        if hasattr(self, 'ladder'):
            keep |= set(self.ladder) | {self.P}
        prev = [x for x in self.built if x < just_built and x not in keep]
        if prev:
            keep.add(max(prev))
        if 1 in self.built:
            keep.add(1)
        if hasattr(self, '_scaf'):
            keep |= set(self._scaf)
        cheap = [v for v in self.built if v not in keep and self.dist.get(v, 99) <= 4]
        cheap.sort(key=lambda v: self.dist[v])
        keep |= set(cheap[:self.keep_alive])
        self.built &= keep
        self._recent.append(just_built)
        self._sb = None


def allocate(ops, starts, n_regs=48):
    latest = {}
    seed_inst = {}
    for k, v in enumerate(starts):
        latest[v] = ('s', k)
        seed_inst[('s', k)] = k
    uses = {}
    insts = []
    for idx, (op, a, b, r) in enumerate(ops):
        ia, ib = latest[a], latest[b]
        insts.append((ia, ib))
        uses.setdefault(ia, []).append(idx)
        uses.setdefault(ib, []).append(idx)
        latest[r] = idx
    last_use = {inst: mx for inst, us in uses.items() for mx in [max(us)]}
    inst_reg = dict(seed_inst)
    free = [r for r in range(len(starts), n_regs)]
    prog = []
    for idx, (op, a, b, r) in enumerate(ops):
        ia, ib = insts[idx]
        ra, rb = inst_reg[ia], inst_reg[ib]
        seen = set()
        for inst, reg in ((ia, ra), (ib, rb)):
            if inst in seen:
                continue
            seen.add(inst)
            if last_use.get(inst) == idx and inst not in seed_inst:
                free.append(reg)
        if not free:
            return None
        d = free.pop()
        inst_reg[idx] = d
        prog.append([op, ra, rb, d])
    return prog


def solve_puzzle(puz, keep_alive=8):
    s = SolverV3(puz, keep_alive=keep_alive)
    ops = s.solve()
    if ops is None: return None
    prog = allocate(ops, puz['starts'])
    if prog is None and keep_alive > 0:
        return solve_puzzle(puz, keep_alive=0)
    return prog

class SolverV5(SolverV3):
    """SolverV3 plus a backward beam reduction over live values and cheap lib atoms."""

    def _ensure_val(self, v):
        if v in self.built:
            return True
        if v in self.libset:
            self.materialize(v)
            return True
        return False

    def beam_plan(self, t, width=24, maxlv=5, alpha=0.35, natom=2500):
        import numpy as _np
        if t in self.built:
            return (0, [])
        live = _np.array(sorted(self.built), dtype=_np.int64)
        live = live[(live >= 2) & (live <= t // 2)]
        atoms = _np.array([v for v in self.libset if 0 < v <= t and self.dist.get(v, 99) <= 3],
                          dtype=_np.int64)
        if len(atoms) > natom:
            atoms = atoms[_np.linspace(0, len(atoms) - 1, natom).astype(int)]
        F = _np.unique(_np.concatenate([live, atoms]))
        if len(F) == 0:
            return None
        F = F[(F >= 2) & (F <= t // 2)]
        if len(F) == 0:
            return None
        bits = int(t).bit_length()
        fb = _np.array([int(x).bit_length() for x in F], dtype=_np.int64)
        F = F[(fb >= 3) & (fb <= bits - 1)]
        if len(F) == 0:
            return None
        fcost = _np.array([0 if int(x) in self.built else self.dist.get(int(x), 99) for x in F],
                          dtype=_np.int64)
        fok = fcost <= 3
        F = F[fok]; fcost = fcost[fok]
        if len(F) == 0:
            return None
        livearr = _np.array(sorted(self.built), dtype=_np.int64)

        def inlive(a):
            if len(livearr) == 0:
                return _np.zeros(len(a), dtype=bool)
            i = _np.searchsorted(livearr, a)
            i = _np.minimum(i, len(livearr) - 1)
            return livearr[i] == a

        def acost(v):
            if v in self.built:
                return 0
            d = self.dist.get(v)
            return d if d is not None and d <= 3 else None

        states = [(0, t, [])]
        best = None
        for _ in range(maxlv):
            nxt = []
            for cost, v, path in states:
                if v in self.built:
                    if best is None or cost < best[0]:
                        best = (cost, path)
                    continue
                if best is not None and cost >= best[0]:
                    continue
                m = F <= v
                if not m.any():
                    continue
                FF = F[m]; FC = fcost[m]
                q = v // FF
                r = v - q * FF
                q2 = q + 1
                r2 = FF * q2 - v
                okq = q >= 2
                okr = (r == 0) | inlive(r)
                for k in _np.nonzero(okq & okr)[0]:
                    rr = int(r[k])
                    nc = cost + 1 + int(FC[k]) + (0 if rr == 0 else 1)
                    if best is not None and nc >= best[0]:
                        continue
                    nxt.append((nc, int(q[k]), path + [(int(q[k]), int(FF[k]), rr, 1)]))
                okq2 = q2 >= 2
                okr2 = inlive(r2) & (r2 > 0) & (FF * q2 <= self.L)
                for k in _np.nonzero(okq2 & okr2)[0]:
                    nc = cost + 2 + int(FC[k])
                    if best is not None and nc >= best[0]:
                        continue
                    nxt.append((nc, int(q2[k]), path + [(int(q2[k]), int(FF[k]), int(r2[k]), -1)]))
                for k in _np.nonzero(okq & (r > 0))[0]:
                    rr = int(r[k])
                    ac = acost(rr)
                    if ac is None or ac == 0:
                        continue
                    nc = cost + 2 + int(FC[k]) + ac
                    if best is not None and nc >= best[0]:
                        continue
                    nxt.append((nc, int(q[k]), path + [(int(q[k]), int(FF[k]), rr, 1)]))
            if not nxt:
                break
            nxt.sort(key=lambda s: s[0] + alpha * _np.log2(s[1] + 1))
            states = nxt[:width]
        return best

    def emit_beam(self, t, path):
        for (q, f, r, sign) in reversed(path):
            if not self._ensure_val(q) or not self._ensure_val(f):
                return False
            pv = self._emit('*', q, f)
            if pv is None:
                return False
            if r:
                if not self._ensure_val(r):
                    return False
                if sign > 0:
                    if self._emit('+', pv, r) is None:
                        return False
                else:
                    if pv <= r or self._emit('-', pv, r) is None:
                        return False
        return t in self.built

    def solve(self):
        for t in self.targets:
            self._recent = self._recent[-3:]
            if t in self.built:
                self._trim(t)
                continue
            done = False
            for m in sorted(self.built, reverse=True):
                if m > t:
                    c = m - t
                    if c > 0 and c in self.built:
                        self._emit('-', m, c); done = True; break
                    continue
                c = t - m
                if c > 0 and c in self.built:
                    self._emit('+', m, c); done = True; break
                if m > 1 and t % m == 0 and t // m in self.built:
                    self._emit('*', m, t // m); done = True; break
                if t > 1 and m % t == 0 and m // t in self.built:
                    self._emit('/', m, m // t); done = True; break
            if done:
                self._trim(t)
                continue
            fp = self.find_pair(t)
            if fp:
                x, y, r, sign = fp
                self.materialize(x); self.materialize(y)
                mv = self._emit('*', x, y)
                if r != 0:
                    self.materialize(r)
                    self._emit('+' if sign > 0 else '-', mv, r)
                self._trim(t)
                continue
            # beam reduction
            b = self.beam_plan(t)
            if b is not None and b[0] > 0 and self.emit_beam(t, b[1]):
                self._trim(t)
                continue
            self._memo = {}
            self._nodes = 0
            c, plan = self.dcost(t, 4)
            self.drealize(t, plan)
            self._trim(t)
        return self.ops



def to_ssa(ops, starts):
    """Rename every definition to a unique id (int = op index; ('s',k) = seed)."""
    cur = {}
    for k, v in enumerate(starts):
        cur[v] = ('s', k)
    sops = []
    for i, (op, a, b, r) in enumerate(ops):
        sa = cur.get(a); sb = cur.get(b)
        if sa is None or sb is None:
            return None
        sops.append((op, sa, sb, i))
        cur[r] = i
    return sops


def allocate_remat(ops, starts, n_regs=48, max_depth=10, max_remat=None):
    """Register allocation with Belady eviction + rematerialization on SSA form.
    Returns prog list or None."""
    sops = to_ssa(ops, starts)
    if sops is None:
        return None
    n = len(sops)
    if max_remat is None:
        max_remat = n
    uses = {}
    for i, (op, sa, sb, r) in enumerate(sops):
        uses.setdefault(sa, []).append(i)
        if sb != sa:
            uses.setdefault(sb, []).append(i)

    avail = {}
    for k in range(len(starts)):
        avail[('s', k)] = k
    free = list(range(len(starts), n_regs))
    ptr = {}
    prog = []
    remat = [0]

    def rem_uses(v):
        lst = uses.get(v)
        if not lst:
            return 0
        p = ptr.get(v, 0)
        return len(lst) - p if p < len(lst) else 0

    def next_use(v, i):
        lst = uses.get(v)
        if not lst:
            return 10 ** 9
        p = ptr.get(v, 0)
        if p >= len(lst):
            return 10 ** 9
        return lst[p] - i

    def snapshot():
        return (dict(avail), list(free), len(prog), dict(ptr), remat[0])

    def restore(s):
        avail.clear(); avail.update(s[0])
        free[:] = s[1]
        del prog[s[2]:]
        ptr.clear(); ptr.update(s[3])
        remat[0] = s[4]

    def evict(i, prot):
        best = None
        for v, reg in avail.items():
            if isinstance(v, tuple):
                continue
            if v in prot:
                continue
            d = next_use(v, i)
            key = d if d < 10 ** 9 else 10 ** 9 + 1
            if best is None or key > best[0]:
                best = (key, v, reg)
        if best is None:
            return False
        del avail[best[1]]
        free.append(best[2])
        return True

    def need(v, i, depth, prot):
        if v in avail:
            prot.add(v)
            return avail[v]
        if isinstance(v, tuple) or depth > max_depth:
            return None
        if remat[0] > max_remat:
            return None
        snap = snapshot()
        plen = len(prot)
        sa, sb = sops[v][1], sops[v][2]
        ra = need(sa, i, depth + 1, prot)
        if ra is None:
            restore(snap); return None
        rb = need(sb, i, depth + 1, prot)
        if rb is None:
            restore(snap); return None
        if not free and not evict(i, prot):
            restore(snap); return None
        d = free.pop()
        prog.append([sops[v][0], ra, rb, d])
        remat[0] += 1
        avail[v] = d
        prot.add(v)
        return d

    for i, (op, sa, sb, r) in enumerate(sops):
        prot = set()
        snap = snapshot()
        ra = need(sa, i, 0, prot)
        rb = need(sb, i, 0, prot)
        if ra is None or rb is None:
            restore(snap)
            return None
        # consume operands at this op
        for u in {sa, sb}:
            ptr[u] = ptr.get(u, 0) + 1
        if r in avail:
            continue
        if not free and not evict(i, prot):
            restore(snap)
            return None
        d = free.pop()
        prog.append([op, ra, rb, d])
        avail[r] = d
        for u in {sa, sb}:
            if u != r and not isinstance(u, tuple) and u in avail and rem_uses(u) == 0:
                free.append(avail.pop(u))
    return prog


# ------------------------------- driver -------------------------------
import sys, os, json, time, glob
import numpy as np

cands = ['/kaggle/input/santa-2026/puzzles.csv', '/kaggle/input/competitions/santa-2026/puzzles.csv',
         '/downloads/competitions/santa-2026/puzzles.csv'] + sorted(glob.glob('/kaggle/input/*/puzzles.csv')) + sorted(glob.glob('/kaggle/input/*/*/puzzles.csv'))
PUZ = next(p for p in cands if os.path.exists(p))
print('using', PUZ, flush=True)

class SolverV6(SolverV5):
    """SolverV5 with a wider backward beam."""
    def beam_plan(self, t, width=None, maxlv=None, alpha=0.35, natom=2500):
        return SolverV5.beam_plan(self, t, width=BEAM_W, maxlv=BEAM_LV, alpha=BEAM_ALPHA, natom=natom)


puz = load_puzzles(PUZ)
order = json.loads(ORDER_JSON)
WORK = '/kaggle/working' if os.path.isdir('/kaggle/working') else '/tmp'

def dict_build(leaves, L):
    base, seen = [], set()
    for v in leaves:
        if 0 < v <= L and v not in seen:
            seen.add(v)
            base.append(v)
    base = base[:NLEAF]
    c1 = {}
    n0 = len(base)
    for i in range(n0):
        a = base[i]
        for j in range(i + 1):
            b = base[j]
            cand = [('+', a, b, a + b)]
            if a > b:
                cand.append(('-', a, b, a - b))
            elif b > a:
                cand.append(('-', b, a, b - a))
            if b and a <= L // b:
                cand.append(('*', a, b, a * b))
            if b and a % b == 0:
                cand.append(('/', a, b, a // b))
            if a and b % a == 0:
                cand.append(('/', b, a, b // a))
            for (op, x, y, r) in cand:
                if 0 < r <= L and r not in seen:
                    c1.setdefault(r, (op, x, y))
    c2 = {}
    for r1 in c1:
        for b in base:
            cand = [('+', r1, b, r1 + b)]
            if r1 > b:
                cand.append(('-', r1, b, r1 - b))
            elif b > r1:
                cand.append(('-', b, r1, b - r1))
            if b and r1 <= L // b:
                cand.append(('*', r1, b, r1 * b))
            if b and r1 % b == 0:
                cand.append(('/', r1, b, r1 // b))
            if r1 and b % r1 == 0:
                cand.append(('/', b, r1, b // r1))
            for (op, x, y, r) in cand:
                if 0 < r <= L and r not in seen and r not in c1 and r not in c2:
                    c2[r] = (op, x, y)
    return c1, c2


def topo(dag, starts):
    out = []
    done = set(starts)
    pending = [v for v, c in dag.items() if c is not None]
    changed = True
    while pending and changed:
        changed = False
        rest = []
        for v in pending:
            op, a, b = dag[v]
            if a in done and b in done:
                out.append(v)
                done.add(v)
                changed = True
            else:
                rest.append(v)
        pending = rest
    return out if not pending else None


class P(SolverV5):
    def beam_plan(self, t, width=None, maxlv=None, alpha=0.35, natom=2500):
        return SolverV5.beam_plan(self, t, width=WD_W, maxlv=WD_LV, alpha=WD_ALPHA, natom=natom)


def plan_dag(puz, verbose=False):
    L = puz['limit']
    starts = list(puz['starts'])
    dag = {s: None for s in starts}
    sol = P(puz, lib_max_nodes=WD_LN, lib_depth=7, keep_alive=1000000)
    targets = sorted(set(puz['targets']), reverse=True)
    for _p in range(PASSES):
        pending = [t for t in targets if t not in dag]
        if not pending:
            break
        done = 0
        extra = {}
        for t_i, t in enumerate(pending):
            if t in dag:
                continue
            if t_i % EVERY == 0:
                leaves = starts + [v for v in dag if dag[v] is not None]
                c1, c2 = dict_build(leaves, L)
                extra = {}
                for v, d in c1.items():
                    extra[v] = (1, d)
                for v, d in c2.items():
                    if v not in extra:
                        extra[v] = (2, d)
            sol.built = set(dag.keys())
            sol.libset = set(dag.keys()) | set(extra.keys()) | set(sol.starts)
            sol.dist = {v: 0 for v in dag}
            sol.dist.update({v: c for v, (c, d) in extra.items()})
            try:
                b = sol.beam_plan(t)
            except Exception:
                b = None
            if b is None or b[0] <= 0:
                continue

            def add_val(v, extra=extra, dag=dag, sset=set(starts)):
                if v in dag or v in sset:
                    return True
                if v not in extra:
                    return False
                c, d = extra[v]
                op, a, bb = d
                if not add_val(a) or not add_val(bb):
                    return False
                dag[v] = (op, a, bb)
                return True

            ok = True
            for (q, f, r, sign) in reversed(b[1]):
                if not (add_val(q) and add_val(f) and (add_val(r) if r else True)):
                    ok = False
                    break
                pv = q * f
                if not (0 < pv <= L):
                    ok = False
                    break
                dag.setdefault(pv, ('*', q, f))
                if r:
                    nv = pv + r if sign > 0 else pv - r
                    if not (0 < nv <= L):
                        ok = False
                        break
                    dag[nv] = ('+', pv, r) if sign > 0 else ('-', pv, r)
            if ok:
                done += 1
        if verbose:
            print('  pass %d cov %d/%d' % (_p, sum(1 for t in targets if t in dag), len(targets)), flush=True)
        if done == 0:
            break
    return dag


def build_puzzle(puz):
    dag = plan_dag(puz)
    seq = topo(dag, puz['starts'])
    if seq is None:
        return None
    prog = allocate_remat([(dag[v][0], dag[v][1], dag[v][2], v) for v in seq], puz['starts'])
    if prog is None or not validate(puz, prog)[0]:
        return None
    return prog


WORK = '/kaggle/working' if os.path.isdir('/kaggle/working') else '/tmp'
T0 = time.time()
TIME_LIMIT = float(os.environ.get('TIME_LIMIT', 6.5 * 3600))
LIM = int(os.environ.get('LIM', '0'))
NPROC = int(os.environ.get('NPROC', '4'))
PUZ_SECS = int(os.environ.get('PUZ_SECS', '120'))

cands = ['/kaggle/input/santa-2026/puzzles.csv', '/kaggle/input/competitions/santa-2026/puzzles.csv',
         '/downloads/competitions/santa-2026/puzzles.csv'] + sorted(glob.glob('/kaggle/input/*/puzzles.csv')) + sorted(glob.glob('/kaggle/input/*/*/puzzles.csv'))
src = next(p for p in cands if os.path.exists(p))
puz = load_puzzles(src)
print('puzzles', len(puz), 'from', src, 'NPROC', NPROC, flush=True)

path = os.path.join(WORK, 'ckpt_widedag_k10.json')
out = json.load(open(path)) if os.path.exists(path) else {}
print('loaded', len(out), flush=True)
ids = [p for p in sorted(puz.keys(), key=lambda p: order.get(p, 0)) if p not in out]
wins = gain = 0


def work(pid):
    import signal
    def _alarm(sig, frm):
        raise TimeoutError('puzzle timeout')
    try:
        signal.signal(signal.SIGALRM, _alarm)
        signal.alarm(PUZ_SECS)
        t = time.time()
        prog = build_puzzle(puz[pid])
        signal.alarm(0)
        return pid, prog, round(time.time() - t, 1)
    except Exception as e:
        return pid, ('ERR ' + repr(e)), -1


if __name__ == '__main__':
    from multiprocessing import Pool
    n = 0
    with Pool(NPROC, maxtasksperchild=40) as pool:
        for pid, prog, dt in pool.imap_unordered(work, ids, chunksize=1):
            print('t', pid, 'cur', order.get(pid, 0), '->', (len(prog) if isinstance(prog, list) else prog), dt, flush=True)
            if isinstance(prog, str):
                continue
            if not prog:
                continue
            out[pid] = prog
            if len(prog) < order.get(pid, 10 ** 9):
                wins += 1
                gain += order.get(pid, 0) - len(prog)
            n += 1
            if n % 25 == 0:
                json.dump(out, open(path + '.tmp', 'w')); os.replace(path + '.tmp', path)
                print('n', n, 'kept', len(out), 'wins', wins, 'gain', gain, 't', round(time.time() - T0), flush=True)
            if LIM and n >= LIM:
                break
            if time.time() - T0 > TIME_LIMIT:
                print('time limit', flush=True)
                break
    json.dump(out, open(path + '.tmp', 'w')); os.replace(path + '.tmp', path)
    print('done kept', len(out), 'wins', wins, 'gain', gain, flush=True)
