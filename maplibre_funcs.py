"""مولّد تلقائياً — مكتبة maplibre لـ APL.

مكتبة maplibre للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية maplibre، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAPLIBRE_FUNCS = {
    "مابليبر_ابستراكتس_فاليدات_لير_سبيسيفيكاتيونس": "maplibre.abstracts.ValidateLayerSpecifications",
    "مابليبر_ابستراكتس_مابتيلير_API": "maplibre.abstracts.MaptilerAPI",
    "مابليبر_باسيمابس_افتح_فري_طبّق": "maplibre.basemaps.OpenFreeMap",
    "مابليبر_باسيمابس_باسيماب": "maplibre.basemaps.Basemap",
    "مابليبر_باسيمابس_باسيماب_إلى_قاموس": "maplibre.basemaps.Basemap.to_dict",
    "مابليبر_باسيمابس_باسيماب_باكجراوند": "maplibre.basemaps.Basemap.background",
    "مابليبر_باسيمابس_باسيماب_فروم_ورل": "maplibre.basemaps.Basemap.from_url",
    "مابليبر_باسيمابس_باسيماب_كارتو_ورل": "maplibre.basemaps.Basemap.carto_url",
    "مابليبر_باسيمابس_باسيماب_مابتيلير_ورل": "maplibre.basemaps.Basemap.maptiler_url",
    "مابليبر_باسيمابس_باسيماب_موديل_بوست_ينيت": "maplibre.basemaps.Basemap.model_post_init",
    "مابليبر_باسيمابس_باسيماب_وبينفريماب_ورل": "maplibre.basemaps.Basemap.openfreemap_url",
    "مابليبر_باسيمابس_باكجراوند": "maplibre.basemaps.background",
    "مابليبر_باسيمابس_طبّق_تيلير": "maplibre.basemaps.MapTiler",
    "مابليبر_باسيمابس_كارتو": "maplibre.basemaps.Carto",
    "مابليبر_باسيمابس_كونستروكت_باسيماب_ستيل": "maplibre.basemaps.construct_basemap_style",
    "مابليبر_باسيمابس_كونستروكت_كارتو_باسيماب_ورل": "maplibre.basemaps.construct_carto_basemap_url",
    "مابليبر_باسيمابس_كونستروكت_مابتيلير_باسيماب_ورل": "maplibre.basemaps.construct_maptiler_basemap_url",
    "مابليبر_باسيمابس_كونستروكت_وبينفريماب_باسيماب_ورل": "maplibre.basemaps.construct_openfreemap_basemap_url",
    "مابليبر_بروجيكتيون_بروجيكتيون_نوع": "maplibre.projection.ProjectionType",
    "مابليبر_بلوجينس_مابوكس_دراو_خيارات": "maplibre.plugins.MapboxDrawOptions",
    "مابليبر_بلوجينس_مابوكس_دراو_كونترولس": "maplibre.plugins.MapboxDrawControls",
    "مابليبر_تيرين_تيرين": "maplibre.terrain.Terrain",
    "مابليبر_ساورسيس_جيو_JSON_ساورك": "maplibre.sources.GeoJSONSource",
    "مابليبر_ساورسيس_راستير_DEM_ساورك": "maplibre.sources.RasterDEMSource",
    "مابليبر_ساورسيس_راستير_تيل_ساورك": "maplibre.sources.RasterTileSource",
    "مابليبر_ساورسيس_راستير_ساورك": "maplibre.sources.RasterSource",
    "مابليبر_ساورسيس_ساورك": "maplibre.sources.Source",
    "مابليبر_ساورسيس_ساورك_نوع": "maplibre.sources.SourceType",
    "مابليبر_ساورسيس_سيمبل_فيتوريس": "maplibre.sources.SimpleFeatures",
    "مابليبر_ساورسيس_سيمبل_فيتوريس_إلى_ساورسيس_قاموس": "maplibre.sources.SimpleFeatures.to_sources_dict",
    "مابليبر_ساورسيس_سيمبل_فيتوريس_إلى_ساورك": "maplibre.sources.SimpleFeatures.to_source",
    "مابليبر_ساورسيس_فيكتور_تيل_ساورك": "maplibre.sources.VectorTileSource",
    "مابليبر_ساورسيس_فيكتور_ساورك": "maplibre.sources.VectorSource",
    "مابليبر_ستريمليت_ست_مابليبر": "maplibre.streamlit.st_maplibre",
    "مابليبر_سكي_سكي": "maplibre.sky.Sky",
    "مابليبر_سكي_سكي_إلى_قاموس": "maplibre.sky.Sky.to_dict",
    "مابليبر_طبّق_بارس_ديك_ليرس": "maplibre.map.parse_deck_layers",
    "مابليبر_طبّق_ساف_طبّق": "maplibre.map.save_map",
    "مابليبر_طبّق_طبّق": "maplibre.map.Map",
    "مابليبر_طبّق_طبّق_أضف_استدعاء": "maplibre.map.Map.add_call",
    "مابليبر_طبّق_طبّق_أضف_بوبوب": "maplibre.map.Map.add_popup",
    "مابليبر_طبّق_طبّق_أضف_تولتيب": "maplibre.map.Map.add_tooltip",
    "مابليبر_طبّق_طبّق_أضف_ديك_ليرس": "maplibre.map.Map.add_deck_layers",
    "مابليبر_طبّق_طبّق_أضف_ساورك": "maplibre.map.Map.add_source",
    "مابليبر_طبّق_طبّق_أضف_كونترول": "maplibre.map.Map.add_control",
    "مابليبر_طبّق_طبّق_أضف_لير": "maplibre.map.Map.add_layer",
    "مابليبر_طبّق_طبّق_أضف_ليرس": "maplibre.map.Map.add_layers",
    "مابليبر_طبّق_طبّق_أضف_مابوكس_دراو": "maplibre.map.Map.add_mapbox_draw",
    "مابليبر_طبّق_طبّق_أضف_ماركير": "maplibre.map.Map.add_marker",
    "مابليبر_طبّق_طبّق_إلى_قاموس": "maplibre.map.Map.to_dict",
    "مابليبر_طبّق_طبّق_إلى_هتمل": "maplibre.map.Map.to_html",
    "مابليبر_طبّق_طبّق_خيارات": "maplibre.map.MapOptions",
    "مابليبر_طبّق_طبّق_خيارات_فاليدات_ستيل": "maplibre.map.MapOptions.validate_style",
    "مابليبر_طبّق_طبّق_ساف": "maplibre.map.Map.save",
    "مابليبر_طبّق_طبّق_ضبط_بروجيكتيون": "maplibre.map.Map.set_projection",
    "مابليبر_طبّق_طبّق_ضبط_بيانات": "maplibre.map.Map.set_data",
    "مابليبر_طبّق_طبّق_ضبط_بينت_بروبيرتي": "maplibre.map.Map.set_paint_property",
    "مابليبر_طبّق_طبّق_ضبط_تيرين": "maplibre.map.Map.set_terrain",
    "مابليبر_طبّق_طبّق_ضبط_ديك_ليرس": "maplibre.map.Map.set_deck_layers",
    "مابليبر_طبّق_طبّق_ضبط_سكي": "maplibre.map.Map.set_sky",
    "مابليبر_طبّق_طبّق_ضبط_صفّي": "maplibre.map.Map.set_filter",
    "مابليبر_طبّق_طبّق_ضبط_فيسيبيليتي": "maplibre.map.Map.set_visibility",
    "مابليبر_طبّق_طبّق_ضبط_لياوت_بروبيرتي": "maplibre.map.Map.set_layout_property",
    "مابليبر_طبّق_طبّق_ضبط_ليغت": "maplibre.map.Map.set_light",
    "مابليبر_طبّق_طبّق_فيت_باوندس": "maplibre.map.Map.fit_bounds",
    "مابليبر_كولورس_قائمة_كمابس": "maplibre.colors.list_cmaps",
    "مابليبر_كولورس_كولور_بريوير": "maplibre.colors.color_brewer",
    "مابليبر_كونترولس_اتريبوتيون_كونترول": "maplibre.controls.AttributionControl",
    "مابليبر_كونترولس_بوبوب": "maplibre.controls.Popup",
    "مابليبر_كونترولس_بوبوب_خيارات": "maplibre.controls.PopupOptions",
    "مابليبر_كونترولس_تيرين_كونترول": "maplibre.controls.TerrainControl",
    "مابليبر_كونترولس_جلوب_كونترول": "maplibre.controls.GlobeControl",
    "مابليبر_كونترولس_جيولوكات_كونترول": "maplibre.controls.GeolocateControl",
    "مابليبر_كونترولس_سكال_كونترول": "maplibre.controls.ScaleControl",
    "مابليبر_كونترولس_سكال_ونيت": "maplibre.controls.ScaleUnit",
    "مابليبر_كونترولس_طبّق_تيلير_جيوكودينج_كونترول": "maplibre.controls.MapTilerGeocodingControl",
    "مابليبر_كونترولس_فولسكرين_كونترول": "maplibre.controls.FullscreenControl",
    "مابليبر_كونترولس_كونترول": "maplibre.controls.Control",
    "مابليبر_كونترولس_كونترول_بوسيتيون": "maplibre.controls.ControlPosition",
    "مابليبر_كونترولس_كونترول_نوع": "maplibre.controls.ControlType",
    "مابليبر_كونترولس_لير_سويتشير_كونترول": "maplibre.controls.LayerSwitcherControl",
    "مابليبر_كونترولس_ماركير": "maplibre.controls.Marker",
    "مابليبر_كونترولس_ماركير_خيارات": "maplibre.controls.MarkerOptions",
    "مابليبر_كونترولس_معلومات_بوكس_كونترول": "maplibre.controls.InfoBoxControl",
    "مابليبر_كونترولس_نافيجاتيون_كونترول": "maplibre.controls.NavigationControl",
    "مابليبر_لير_لير": "maplibre.layer.Layer",
    "مابليبر_لير_لير_ضبط_بينت_بروبس": "maplibre.layer.Layer.set_paint_props",
    "مابليبر_لير_لير_ضبط_لياوت_بروبس": "maplibre.layer.Layer.set_layout_props",
    "مابليبر_لير_لير_فاليدات_ساورك": "maplibre.layer.Layer.validate_source",
    "مابليبر_لير_لير_فيكس_بينت": "maplibre.layer.Layer.fix_paint",
    "مابليبر_لير_لير_نوع": "maplibre.layer.LayerType",
    "مابليبر_ليغت_ليغت": "maplibre.light.Light",
    "مابليبر_وتيلس_جلب_باوندس": "maplibre.utils.get_bounds",
    "مابليبر_وتيلس_جيوبانداس_إلى_جيوجسون": "maplibre.utils.geopandas_to_geojson",
    "مابليبر_وتيلس_جيوميتري_نوع": "maplibre.utils.GeometryType",
    "مابليبر_وتيلس_دف_إلى_جيوجسون": "maplibre.utils.df_to_geojson",
    "مابليبر_يبيويدجيت_طبّق_ويدجيت": "maplibre.ipywidget.MapWidget",
    "مابليبر_يبيويدجيت_طبّق_ويدجيت_أضف_استدعاء": "maplibre.ipywidget.MapWidget.add_call",
    "مابليبر_يبيويدجيت_طبّق_ويدجيت_وس_ميساج_كويوي": "maplibre.ipywidget.MapWidget.use_message_queue",
    "مابليبر_يكسبريس_سطر": "maplibre.express.line",
    "مابليبر_يكسبريس_سيركل": "maplibre.express.circle",
    "مابليبر_يكسبريس_سيمبل_لير": "maplibre.express.SimpleLayer",
    "مابليبر_يكسبريس_سيمبل_لير_إلى_طبّق": "maplibre.express.SimpleLayer.to_map",
    "مابليبر_يكسبريس_سيمبل_لير_كولور": "maplibre.express.SimpleLayer.color",
    "مابليبر_يكسبريس_سيمبل_لير_كولور_بين": "maplibre.express.SimpleLayer.color_bin",
    "مابليبر_يكسبريس_سيمبل_لير_كولور_كاتيجوري": "maplibre.express.SimpleLayer.color_category",
    "مابليبر_يكسبريس_سيمبل_لير_كولور_كوانتيل": "maplibre.express.SimpleLayer.color_quantile",
    "مابليبر_يكسبريس_سيمبل_لير_موديل_بوست_ينيت": "maplibre.express.SimpleLayer.model_post_init",
    "مابليبر_يكسبريس_سيمبل_لير_وباسيتي": "maplibre.express.SimpleLayer.opacity",
    "مابليبر_يكسبريس_سيمبل_لير_ينتيربولات_كولور": "maplibre.express.SimpleLayer.interpolate_color",
    "مابليبر_يكسبريس_طبّق_ثيس": "maplibre.express.map_this",
    "مابليبر_يكسبريس_فيل": "maplibre.express.fill",
    "مابليبر_يكسبريس_فيل_سطر_سيركل": "maplibre.express.fill_line_circle",
    "مابليبر_يكسبريس_فيل_يكستروسيون": "maplibre.express.fill_extrusion",
    "مابليبر_يكسبريس_مسار_هل_جيوجسون_ورل": "maplibre.express.path_is_geojson_url",
    "مابليبر_يكسبريسيونس_جلب_جيوميتري_نوع": "maplibre.expressions.get_geometry_type",
    "مابليبر_يكسبريسيونس_جلب_كولومن": "maplibre.expressions.get_column",
    "مابليبر_يكسبريسيونس_جيوميتري_نوع": "maplibre.expressions.GeometryType",
    "مابليبر_يكسبريسيونس_جيوميتري_نوع_صفّي": "maplibre.expressions.geometry_type_filter",
    "مابليبر_يكسبريسيونس_ستيب_يكسبر": "maplibre.expressions.step_expr",
    "مابليبر_يكسبريسيونس_صفّي_يكسبر": "maplibre.expressions.filter_expr",
    "مابليبر_يكسبريسيونس_طابق_يكسبر": "maplibre.expressions.match_expr",
    "مابليبر_يكسبريسيونس_كوانتيل_ستيب_يكسبر": "maplibre.expressions.quantile_step_expr",
    "مابليبر_يكسبريسيونس_كولور_ستيب_يكسبر": "maplibre.expressions.color_step_expr",
    "مابليبر_يكسبريسيونس_كولور_طابق_يكسبر": "maplibre.expressions.color_match_expr",
    "مابليبر_يكسبريسيونس_كولور_كوانتيل_ستيب_يكسبر": "maplibre.expressions.color_quantile_step_expr",
    "مابليبر_يكسبريسيونس_مدى_صفّي": "maplibre.expressions.range_filter",
    "مابليبر_يكسبريسيونس_يكوال_بينس_ستيب_يكسبر": "maplibre.expressions.equal_bins_step_expr",
    "مابليبر_يكسبريسيونس_ينتيربولات": "maplibre.expressions.interpolate",
    "مابليبر_يكسبيريمينتال_بيدانتيك_سير": "maplibre.experimental.PydanticSer",
    "مابليبر_يكسبيريمينتال_بيدانتيك_سير_إلى_قاموس": "maplibre.experimental.PydanticSer.to_dict",
    "مابليبر_يكسبيريمينتال_بيدانتيك_سير_موديل_فرّغ": "maplibre.experimental.PydanticSer.model_dump",
    "مابليبر_يكسبيريمينتال_بينت_بروبيرتيس": "maplibre.experimental.PaintProperties",
    "مابليبر_يكسبيريمينتال_جيو_JSO_نيفيابل": "maplibre.experimental.GeoJSONifyable",
    "مابليبر_يكسبيريمينتال_جيو_JSO_نيفيابل_كولور": "maplibre.experimental.GeoJSONifyable.color",
    "مابليبر_يكسبيريمينتال_جيو_JSO_نيفيابل_كولور_بينس": "maplibre.experimental.GeoJSONifyable.color_bins",
    "مابليبر_يكسبيريمينتال_جيو_JSO_نيفيابل_كولور_ستيبس": "maplibre.experimental.GeoJSONifyable.color_steps",
    "مابليبر_يكسبيريمينتال_جيو_JSO_نيفيابل_كولور_كوانتيل": "maplibre.experimental.GeoJSONifyable.color_quantile",
    "مابليبر_يكسبيريمينتال_سطر_لير": "maplibre.experimental.LineLayer",
    "مابليبر_يكسبيريمينتال_سطر_لير_بيانات_فاليداتور": "maplibre.experimental.LineLayer.data_validator",
    "مابليبر_يكسبيريمينتال_فيتوريس_كوليكتيون": "maplibre.experimental.FeaturesCollection",
    "مابليبر_يكسبيريمينتال_فيتوريس_كوليكتيون_إلى_ساورك": "maplibre.experimental.FeaturesCollection.to_source",
    "مابليبر_يكسبيريمينتال_فيتوريس_كوليكتيون_سطر": "maplibre.experimental.FeaturesCollection.line",
    "مابليبر_يكسبيريمينتال_فيتوريس_كوليكتيون_فيل": "maplibre.experimental.FeaturesCollection.fill",
    "مابليبر_يكسبيريمينتال_فيتوريس_كوليكتيون_كولور": "maplibre.experimental.FeaturesCollection.color",
    "مابليبر_يكسبيريمينتال_لياوت_بروبيرتيس": "maplibre.experimental.LayoutProperties",
}

MAPLIBRE_CONSTS = {
    "مابليبر_باسيمابس_مابليبر_DEMO_TILES": "maplibre.basemaps.MAPLIBRE_DEMO_TILES",
    "مابليبر_ساورسيس_CRS": "maplibre.sources.CRS",
    "مابليبر_طبّق_بيديك": "maplibre.map.PYDECK",
    "مابليبر_طبّق_جيوبانداس": "maplibre.map.GEOPANDAS",
    "مابليبر_طبّق_طبّق_ميساج": "maplibre.map.Map.MESSAGE",
    "مابليبر_كولورس_CMAPS_JSON": "maplibre.colors.CMAPS_JSON",
    "مابليبر_وارنينج_ميساج": "maplibre.WARNING_MESSAGE",
    "مابليبر_وتيلس_جيوميتري_نوع_LINE_نص": "maplibre.utils.GeometryType.LINE_STRING",
    "مابليبر_وتيلس_جيوميتري_نوع_POINT": "maplibre.utils.GeometryType.POINT",
    "مابليبر_وتيلس_جيوميتري_نوع_بوليجون": "maplibre.utils.GeometryType.POLYGON",
}

IMPORT_MODULES = ['maplibre', 'maplibre.abstracts', 'maplibre.basemaps', 'maplibre.colors', 'maplibre.config', 'maplibre.controls', 'maplibre.experimental', 'maplibre.express', 'maplibre.expressions', 'maplibre.ipywidget', 'maplibre.layer', 'maplibre.light', 'maplibre.map', 'maplibre.plugins', 'maplibre.projection', 'maplibre.sky', 'maplibre.sources', 'maplibre.streamlit', 'maplibre.terrain', 'maplibre.utils']
IMPORT_CHECK = r"(?<![\w.])(?:maplibre)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAPLIBRE_HELP = [
    "# maplibre - مكتبة maplibre للغة APL",
]

_MAPLIBRE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _maplibre_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAPLIBRE_CONSTS:
        return MAPLIBRE_CONSTS[word]
    if word in MAPLIBRE_FUNCS:
        return MAPLIBRE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAPLIBRE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAPLIBRE_TOKEN.sub(_maplibre_replace, text)
