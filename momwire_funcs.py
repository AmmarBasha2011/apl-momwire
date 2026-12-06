"""مولّد تلقائياً — مكتبة momwire لـ APL.

مكتبة momwire للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية momwire، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOMWIRE_FUNCS = {
    "موموير_اري_بلوك_اري_بلوك": "momwire.array_block.ArrayBlock",
    "موموير_اري_بلوك_اري_بلوك_إحصاءات": "momwire.array_block.ArrayBlock.stats",
    "موموير_اري_بلوك_اري_بلوك_إلى_دينس": "momwire.array_block.ArrayBlock.to_dense",
    "موموير_اري_بلوك_اري_بلوك_ستوراج": "momwire.array_block.ArrayBlock.storage",
    "موموير_اري_بلوك_اري_بلوك_سولفير": "momwire.array_block.ArrayBlockSolver",
    "موموير_اري_بلوك_اري_بلوك_سولفير_اري_قسّم": "momwire.array_block.ArrayBlockSolver.array_partition",
    "موموير_اري_بلوك_اري_بلوك_سولفير_بويلد_اري_بلوكس": "momwire.array_block.ArrayBlockSolver.build_array_blocks",
    "موموير_اري_بلوك_اري_بلوك_سولفير_سولفير_دياج": "momwire.array_block.ArrayBlockSolver.solver_diag",
    "موموير_اري_بلوك_اري_بلوك_ماتفيك": "momwire.array_block.ArrayBlock.matvec",
    "موموير_اري_بلوك_اري_بلوك_ماتمات": "momwire.array_block.ArrayBlock.matmat",
    "موموير_اري_بلوك_اري_بلوك_نو_ريبيتس": "momwire.array_block.ArrayBlockNoRepeats",
    "موموير_اري_بلوك_اري_قسّم": "momwire.array_block.ArrayPartition",
    "موموير_اري_بلوك_اري_قسّم_شاب_ريبريسينتاتيفيس": "momwire.array_block.ArrayPartition.shape_representatives",
    "موموير_اري_بلوك_ذاكرة_مؤقتة_إحصاءات": "momwire.array_block.cache_stats",
    "موموير_اري_بلوك_ريسيت_اري_كاتشيس": "momwire.array_block.reset_array_caches",
    "موموير_اري_بلوك_لاتيك_FFT_ونافيلابل": "momwire.array_block.LatticeFFTUnavailable",
    "موموير_اري_بلوك_لاتيك_اري_بلوك": "momwire.array_block.LatticeArrayBlock",
    "موموير_اري_بلوك_لاتيك_اري_بلوك_إحصاءات": "momwire.array_block.LatticeArrayBlock.stats",
    "موموير_اري_بلوك_لاتيك_اري_بلوك_إلى_دينس": "momwire.array_block.LatticeArrayBlock.to_dense",
    "موموير_اري_بلوك_لاتيك_اري_بلوك_ستوراج": "momwire.array_block.LatticeArrayBlock.storage",
    "موموير_اري_بلوك_لاتيك_اري_بلوك_ماتفيك": "momwire.array_block.LatticeArrayBlock.matvec",
    "موموير_اري_بلوك_لاتيك_اري_بلوك_ماتمات": "momwire.array_block.LatticeArrayBlock.matmat",
    "موموير_اري_بلوك_وير_إلى_يليمينت": "momwire.array_block.wire_to_element",
    "موموير_اري_بلوك_يليمينت_جراوبس": "momwire.array_block.element_groups",
    "موموير_بسبلين_B_سبلين_سولفير": "momwire.bspline.BSplineSolver",
    "موموير_بسبلين_B_سبلين_سولفير_بورت_سيتيس": "momwire.bspline.BSplineSolver.port_sites",
    "موموير_بسبلين_B_سبلين_سولفير_بورت_سيتيس_سويبت": "momwire.bspline.BSplineSolver.port_sites_swept",
    "موموير_بسبلين_B_سبلين_سولفير_بوريد_سيرف_ريفوسال": "momwire.bspline.BSplineSolver.buried_serve_refusal",
    "موموير_بسبلين_B_سبلين_سولفير_فيد_بلاسيمينتس": "momwire.bspline.BSplineSolver.feed_placements",
    "موموير_بسبلين_B_سبلين_سولفير_كورينت_سلوبيس": "momwire.bspline.BSplineSolver.current_slopes",
    "موموير_بسبلين_B_سبلين_سولفير_كورينتس_عند_كنوتس": "momwire.bspline.BSplineSolver.currents_at_knots",
    "موموير_بسبلين_B_سبلين_سولفير_كومبوت_بورت_سولوتيون": "momwire.bspline.BSplineSolver.compute_port_solution",
    "موموير_بسبلين_B_سبلين_سولفير_كومبوت_ي_ماتريكس": "momwire.bspline.BSplineSolver.compute_y_matrix",
    "موموير_بسبلين_B_سبلين_سولفير_كومبوت_يمبيدانك": "momwire.bspline.BSplineSolver.compute_impedance",
    "موموير_بسبلين_B_سبلين_سولفير_كومبوت_يمبيدانك_سويبت": "momwire.bspline.BSplineSolver.compute_impedance_swept",
    "موموير_بسبلين_B_سبلين_سولفير_وير_لوس_بوير": "momwire.bspline.BSplineSolver.wire_loss_power",
    "موموير_بسبلين_B_سبلين_سولفير_يكستينديد_كيرنيل_ويريس": "momwire.bspline.BSplineSolver.extended_kernel_wires",
    "موموير_بسبلين_بيلو_ريتش_ريفوسال": "momwire.bspline.below_reach_refusal",
    "موموير_بولس_بولس_سولفير": "momwire.pulse.PulseSolver",
    "موموير_بولس_بولس_سولفير_فيد_بلاسيمينتس": "momwire.pulse.PulseSolver.feed_placements",
    "موموير_بولس_بولس_سولفير_كورينتس_عند_كنوتس": "momwire.pulse.PulseSolver.currents_at_knots",
    "موموير_بولس_بولس_سولفير_كومبوت_بورت_سولوتيون": "momwire.pulse.PulseSolver.compute_port_solution",
    "موموير_بولس_بولس_سولفير_كومبوت_ي_ماتريكس": "momwire.pulse.PulseSolver.compute_y_matrix",
    "موموير_بولس_بولس_سولفير_كومبوت_يمبيدانك": "momwire.pulse.PulseSolver.compute_impedance",
    "موموير_رازور_ديريف_ن_قب_مسار": "momwire.razor.derive_n_qp_path",
    "موموير_رازور_رازور_سولفير": "momwire.razor.RazorSolver",
    "موموير_رازور_رازور_سولفير_بوريد_سيرف_ريفوسال": "momwire.razor.RazorSolver.buried_serve_refusal",
    "موموير_رازور_رازور_سولفير_حمّل_بلاسيمينتس": "momwire.razor.RazorSolver.load_placements",
    "موموير_رازور_رازور_سولفير_فيد_بلاسيمينتس": "momwire.razor.RazorSolver.feed_placements",
    "موموير_رازور_رازور_سولفير_كورينت_سلوبيس": "momwire.razor.RazorSolver.current_slopes",
    "موموير_رازور_رازور_سولفير_كورينتس_عند_كنوتس": "momwire.razor.RazorSolver.currents_at_knots",
    "موموير_رازور_رازور_سولفير_كومبوت_بورت_سولوتيون": "momwire.razor.RazorSolver.compute_port_solution",
    "موموير_رازور_رازور_سولفير_كومبوت_ي_ماتريكس": "momwire.razor.RazorSolver.compute_y_matrix",
    "موموير_رازور_رازور_سولفير_كومبوت_يمبيدانك": "momwire.razor.RazorSolver.compute_impedance",
    "موموير_رازور_رازور_سولفير_كومبوت_يمبيدانك_سويبت": "momwire.razor.RazorSolver.compute_impedance_swept",
    "موموير_رازور_رازور_سولفير_لومبيد_حمّل_بوير": "momwire.razor.RazorSolver.lumped_load_power",
    "موموير_رازور_رازور_سولفير_وير_لوس_بوير": "momwire.razor.RazorSolver.wire_loss_power",
    "موموير_رازور_رازور_سولفير_يكستينديد_كيرنيل_ويريس": "momwire.razor.RazorSolver.extended_kernel_wires",
    "موموير_سينوسويدال_ادفيس_راديوس_ستيب": "momwire.sinusoidal.advise_radius_step",
    "موموير_سينوسويدال_جاليركين_سينوسويدال_جاليركين_سولفير": "momwire.sinusoidal_galerkin.SinusoidalGalerkinSolver",
    "موموير_سينوسويدال_جاليركين_سينوسويدال_جاليركين_سولفير_كومبوت_بورت_سولوتيون": "momwire.sinusoidal_galerkin.SinusoidalGalerkinSolver.compute_port_solution",
    "موموير_سينوسويدال_جاليركين_سينوسويدال_جاليركين_سولفير_كومبوت_ي_ماتريكس": "momwire.sinusoidal_galerkin.SinusoidalGalerkinSolver.compute_y_matrix",
    "موموير_سينوسويدال_جاليركين_سينوسويدال_جاليركين_سولفير_كومبوت_يمبيدانك": "momwire.sinusoidal_galerkin.SinusoidalGalerkinSolver.compute_impedance",
    "موموير_سينوسويدال_جاليركين_سينوسويدال_جاليركين_سولفير_كومبوت_يمبيدانك_سويبت": "momwire.sinusoidal_galerkin.SinusoidalGalerkinSolver.compute_impedance_swept",
    "موموير_سينوسويدال_جاليركين_سينوسويدال_جاليركين_سولفير_يكستينديد_كيرنيل_ويريس": "momwire.sinusoidal_galerkin.SinusoidalGalerkinSolver.extended_kernel_wires",
    "موموير_سينوسويدال_راديوس_ستيب_جونكتيون": "momwire.sinusoidal.RadiusStepJunction",
    "موموير_سينوسويدال_راديوس_ستيب_جونكتيونس": "momwire.sinusoidal.radius_step_junctions",
    "موموير_سينوسويدال_راديوس_ستيب_ميساج": "momwire.sinusoidal.radius_step_message",
    "موموير_سينوسويدال_سينوسويدال_باسيس_سامبلير": "momwire.sinusoidal.SinusoidalBasisSampler",
    "موموير_سينوسويدال_سينوسويدال_باسيس_سامبلير_سامبليس": "momwire.sinusoidal.SinusoidalBasisSampler.samples",
    "موموير_سينوسويدال_سينوسويدال_باسيس_سامبلير_نهاية_قيم": "momwire.sinusoidal.SinusoidalBasisSampler.end_values",
    "موموير_سينوسويدال_سينوسويدال_سولفير": "momwire.sinusoidal.SinusoidalSolver",
    "موموير_سينوسويدال_سينوسويدال_سولفير_فيد_بلاسيمينتس": "momwire.sinusoidal.SinusoidalSolver.feed_placements",
    "موموير_سينوسويدال_سينوسويدال_سولفير_كورينت_سلوبيس": "momwire.sinusoidal.SinusoidalSolver.current_slopes",
    "موموير_سينوسويدال_سينوسويدال_سولفير_كورينتس_عند_كنوتس": "momwire.sinusoidal.SinusoidalSolver.currents_at_knots",
    "موموير_سينوسويدال_سينوسويدال_سولفير_كومبوت_بورت_سولوتيون": "momwire.sinusoidal.SinusoidalSolver.compute_port_solution",
    "موموير_سينوسويدال_سينوسويدال_سولفير_كومبوت_ي_ماتريكس": "momwire.sinusoidal.SinusoidalSolver.compute_y_matrix",
    "موموير_سينوسويدال_سينوسويدال_سولفير_كومبوت_يمبيدانك": "momwire.sinusoidal.SinusoidalSolver.compute_impedance",
    "موموير_سينوسويدال_سينوسويدال_سولفير_كومبوت_يمبيدانك_سويبت": "momwire.sinusoidal.SinusoidalSolver.compute_impedance_swept",
    "موموير_سينوسويدال_سينوسويدال_سولفير_وير_لوس_بوير": "momwire.sinusoidal.SinusoidalSolver.wire_loss_power",
    "موموير_هارينجتون_هارينجتون_سولفير": "momwire.harrington.HarringtonSolver",
    "موموير_هارينجتون_هارينجتون_سولفير_كورينت_سلوبيس": "momwire.harrington.HarringtonSolver.current_slopes",
    "موموير_هماتريكس_H_ماتريكس_سولفير": "momwire.hmatrix.HMatrixSolver",
    "موموير_هماتريكس_H_ماتريكس_سولفير_بويلد_قسّم": "momwire.hmatrix.HMatrixSolver.build_partition",
    "موموير_هماتريكس_H_ماتريكس_سولفير_بويلد_هماتريكس": "momwire.hmatrix.HMatrixSolver.build_hmatrix",
    "موموير_هماتريكس_H_ماتريكس_سولفير_زبلوك": "momwire.hmatrix.HMatrixSolver.zblock",
    "موموير_هماتريكس_H_ماتريكس_سولفير_قسّم_ريبورت": "momwire.hmatrix.HMatrixSolver.partition_report",
    "موموير_هماتريكس_H_ماتريكس_سولفير_قسّم_ريبورت_جسونل": "momwire.hmatrix.HMatrixSolver.partition_report_jsonl",
    "موموير_هماتريكس_H_ماتريكس_سولفير_كومبوت_بورت_سولوتيون": "momwire.hmatrix.HMatrixSolver.compute_port_solution",
    "موموير_هماتريكس_H_ماتريكس_سولفير_كومبوت_ي_ماتريكس": "momwire.hmatrix.HMatrixSolver.compute_y_matrix",
    "موموير_هماتريكس_H_ماتريكس_سولفير_كومبوت_يمبيدانك": "momwire.hmatrix.HMatrixSolver.compute_impedance",
    "موموير_هماتريكس_H_ماتريكس_سولفير_كومبوت_يمبيدانك_سويبت": "momwire.hmatrix.HMatrixSolver.compute_impedance_swept",
    "موموير_هماتريكس_H_ماتريكس_فراجمينتيد": "momwire.hmatrix.HMatrixFragmented",
}

MOMWIRE_CONSTS = {
    "موموير_بسبلين_B_سبلين_سولفير_فيتور_سولفير": "momwire.bspline.BSplineSolver.FEATURE_SOLVER",
    "موموير_بسبلين_IMAGE_REUSE_FILLS": "momwire.bspline.IMAGE_REUSE_FILLS",
    "موموير_بسبلين_SAME_EDGE_بانديد_EDGES": "momwire.bspline.SAME_EDGE_BANDED_EDGES",
    "موموير_بسبلين_افتراضي_N_QP_PAIR": "momwire.bspline.DEFAULT_N_QP_PAIR",
    "موموير_بسبلين_بوريد_N_QP_PAIR": "momwire.bspline.BURIED_N_QP_PAIR",
    "موموير_بسبلين_سينجولار_ينريتشمينت_NEVER": "momwire.bspline.SINGULAR_ENRICHMENT_NEVER",
    "موموير_رازور_PATH_ORDER_FINE": "momwire.razor.PATH_ORDER_FINE",
    "موموير_رازور_PATH_ORDER_KH_سويتش": "momwire.razor.PATH_ORDER_KH_SWITCH",
    "موموير_رازور_PATH_ORDER_كورس": "momwire.razor.PATH_ORDER_COARSE",
    "موموير_رازور_جونكتيون_TOL": "momwire.razor.JUNCTION_TOL",
    "موموير_رازور_رازور_سولفير_EXACT_كيرنيل_FIXED_GAP_FEED": "momwire.razor.RazorSolver.EXACT_KERNEL_FIXED_GAP_FEED",
    "موموير_رازور_رازور_سولفير_فيتور_سولفير": "momwire.razor.RazorSolver.FEATURE_SOLVER",
    "موموير_رازور_سينجولار_ينريتشمينت_NEVER": "momwire.razor.SINGULAR_ENRICHMENT_NEVER",
    "موموير_سينوسويدال_جاليركين_افتراضي_FILL": "momwire.sinusoidal_galerkin.DEFAULT_FILL",
    "موموير_سينوسويدال_جاليركين_سينجولار_ينريتشمينت_NEVER": "momwire.sinusoidal_galerkin.SINGULAR_ENRICHMENT_NEVER",
    "موموير_سينوسويدال_جاليركين_سينوسويدال_جاليركين_سولفير_فيتور_سولفير": "momwire.sinusoidal_galerkin.SinusoidalGalerkinSolver.FEATURE_SOLVER",
    "موموير_سينوسويدال_سينجولار_ينريتشمينت_NEVER": "momwire.sinusoidal.SINGULAR_ENRICHMENT_NEVER",
    "موموير_سينوسويدال_سينوسويدال_سولفير_فيتور_سولفير": "momwire.sinusoidal.SinusoidalSolver.FEATURE_SOLVER",
    "موموير_نيتوركس_C_LIGHT": "momwire.networks.C_LIGHT",
    "موموير_نيتوركس_FEET_PER_M": "momwire.networks.FEET_PER_M",
    "موموير_نيتوركس_NEPER_PER_DB": "momwire.networks.NEPER_PER_DB",
    "موموير_نيتوركس_RCOND_سوسبيكت": "momwire.networks.RCOND_SUSPECT",
    "موموير_نيتوركس_RCOND_سينجولار": "momwire.networks.RCOND_SINGULAR",
    "موموير_نيتوركس_Z_REF_افتراضي": "momwire.networks.Z_REF_DEFAULT",
    "موموير_هماتريكس_H_ماتريكس_سولفير_SWEPT_DENSE_MAX_BASES": "momwire.hmatrix.HMatrixSolver.SWEPT_DENSE_MAX_BASES",
    "موموير_هماتريكس_افتراضي_ACA_TOL": "momwire.hmatrix.DEFAULT_ACA_TOL",
    "موموير_هماتريكس_افتراضي_SOMM_Z_ريسيدوال_TOL": "momwire.hmatrix.DEFAULT_SOMM_Z_RESIDUAL_TOL",
    "موموير_هماتريكس_افتراضي_SOMM_ريسيدوال_TOL": "momwire.hmatrix.DEFAULT_SOMM_RESIDUAL_TOL",
}

IMPORT_MODULES = ['momwire', 'momwire.array_block', 'momwire.bspline', 'momwire.harrington', 'momwire.hmatrix', 'momwire.networks', 'momwire.pulse', 'momwire.razor', 'momwire.sinusoidal', 'momwire.sinusoidal_galerkin']
IMPORT_CHECK = r"(?<![\w.])(?:momwire)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOMWIRE_HELP = [
    "# momwire - مكتبة momwire للغة APL",
]

_MOMWIRE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _momwire_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOMWIRE_CONSTS:
        return MOMWIRE_CONSTS[word]
    if word in MOMWIRE_FUNCS:
        return MOMWIRE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOMWIRE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOMWIRE_TOKEN.sub(_momwire_replace, text)
