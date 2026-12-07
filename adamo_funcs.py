"""مولّد تلقائياً — مكتبة adamo لـ APL.

مكتبة adamo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adamo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADAMO_FUNCS = {
    "ادامو_إحصاءات_بونج_توبيك": "adamo.stats.pong_topic",
    "ادامو_إحصاءات_بينج_توبيك": "adamo.stats.ping_topic",
    "ادامو_إحصاءات_ريجيم": "adamo.stats.Regime",
    "ادامو_إحصاءات_لاتينسي_إحصاءات": "adamo.stats.LatencyStats",
    "ادامو_إحصاءات_لاتينسي_إحصاءات_بارس": "adamo.stats.LatencyStats.parse",
    "ادامو_إحصاءات_ميسور_رت": "adamo.stats.measure_rtt",
    "ادامو_إحصاءات_هيرتبيت_توبيك": "adamo.stats.heartbeat_topic",
    "ادامو_إحصاءات_واتش_لاتينسي": "adamo.stats.watch_latency",
    "ادامو_اكتواتيون_بوليسي": "adamo.ActuationPolicy",
    "ادامو_اوديو_ابليكاتيون": "adamo.AudioApplication",
    "ادامو_اوديو_اوتبوت": "adamo.AudioOutput",
    "ادامو_اوديو_بليباك": "adamo.AudioPlayback",
    "ادامو_اوديو_بليباك_أغلق": "adamo.AudioPlayback.close",
    "ادامو_اوديو_بليباك_إحصاءات": "adamo.AudioPlayback.stats",
    "ادامو_اوديو_تراك": "adamo.AudioTrack",
    "ادامو_اوديو_تراك_أغلق": "adamo.AudioTrack.close",
    "ادامو_اوديو_تراك_سيند": "adamo.AudioTrack.send",
    "ادامو_اوديو_تشانيلس": "adamo.AudioChannels",
    "ادامو_اوديو_ريسيفير": "adamo.AudioReceiver",
    "ادامو_اوديو_ريسيفير_أغلق": "adamo.AudioReceiver.close",
    "ادامو_اوديو_ريسيفير_إحصاءات": "adamo.AudioReceiver.stats",
    "ادامو_اوديو_ريسيفير_ريكف": "adamo.AudioReceiver.recv",
    "ادامو_اوديو_عينة_معدل": "adamo.AudioSampleRate",
    "ادامو_اوديو_فرام": "adamo.AudioFrame",
    "ادامو_اوديو_فرام_دوراتيون": "adamo.AudioFrameDuration",
    "ادامو_اوديو_ينبوت": "adamo.AudioInput",
    "ادامو_باتشيس": "adamo.Batches",
    "ادامو_بوبليشير": "adamo.Publisher",
    "ادامو_بوبليشير_أغلق": "adamo.Publisher.close",
    "ادامو_بوبليشير_بوت": "adamo.Publisher.put",
    "ادامو_تاسك_رونير": "adamo.TaskRunner",
    "ادامو_تاسك_رونير_ادفانك": "adamo.TaskRunner.advance",
    "ادامو_تاسك_رونير_ريسيت": "adamo.TaskRunner.reset",
    "ادامو_تاسك_رونير_سيليكت": "adamo.TaskRunner.select",
    "ادامو_ترينينج": "adamo.Training",
    "ادامو_ترينينج_إيقاف": "adamo.Training.stop",
    "ادامو_ترينينج_ادام_بارامس": "adamo.training.AdamParams",
    "ادامو_ترينينج_اري": "adamo.training.array",
    "ادامو_ترينينج_اري_أجزاء": "adamo.training.array_parts",
    "ادامو_ترينينج_بيمانوال_ارمس": "adamo.training.BimanualArms",
    "ادامو_ترينينج_جريبير": "adamo.training.Gripper",
    "ادامو_ترينينج_جوينتس": "adamo.training.Joints",
    "ادامو_ترينينج_داتوم": "adamo.training.Datum",
    "ادامو_ترينينج_ريتورنيد": "adamo.training.returned",
    "ادامو_ترينينج_ساف_حالة": "adamo.Training.save_state",
    "ادامو_ترينينج_ساف_حالة_اسينك": "adamo.Training.save_state_async",
    "ادامو_ترينينج_ساف_ويغتس": "adamo.Training.save_weights",
    "ادامو_ترينينج_ساف_ويغتس_اسينك": "adamo.Training.save_weights_async",
    "ادامو_ترينينج_سيتليد_اسينك": "adamo.training.settled_async",
    "ادامو_ترينينج_فرام_بوينتير": "adamo.training.FramePointer",
    "ادامو_ترينينج_فروم_حالة": "adamo.Training.from_state",
    "ادامو_ترينينج_فوتور": "adamo.TrainingFuture",
    "ادامو_ترينينج_فوتور_نتيجة": "adamo.TrainingFuture.result",
    "ادامو_ترينينج_فوتور_نتيجة_اسينك": "adamo.TrainingFuture.result_async",
    "ادامو_ترينينج_فوروارد_باكوارد": "adamo.Training.forward_backward",
    "ادامو_ترينينج_فوروارد_باكوارد_اسينك": "adamo.Training.forward_backward_async",
    "ادامو_ترينينج_كومبوت_نورم_إحصاءات": "adamo.Training.compute_norm_stats",
    "ادامو_ترينينج_كونترولس": "adamo.training.Controls",
    "ادامو_ترينينج_كونفيرم_ريبلاك": "adamo.training.confirm_replace",
    "ادامو_ترينينج_موديل_ينبوت": "adamo.training.ModelInput",
    "ادامو_ترينينج_نتيجة_اسينك": "adamo.training.result_async",
    "ادامو_ترينينج_وبتيم_ستيب": "adamo.Training.optim_step",
    "ادامو_ترينينج_وبتيم_ستيب_اسينك": "adamo.Training.optim_step_async",
    "ادامو_ترينينج_يماج_أجزاء": "adamo.training.image_parts",
    "ادامو_ترينينج_يمبوديمينت": "adamo.training.Embodiment",
    "ادامو_ترينينج_يمبوديمينت_أجزاء": "adamo.training.embodiment_parts",
    "ادامو_حالة_ستور": "adamo.StateStore",
    "ادامو_حالة_ستور_احذف": "adamo.StateStore.delete",
    "ادامو_حالة_ستور_جلب": "adamo.StateStore.get",
    "ادامو_حالة_ستور_جلب_جسون": "adamo.StateStore.get_json",
    "ادامو_حالة_ستور_ضبط": "adamo.StateStore.set",
    "ادامو_داتاسيت": "adamo.Dataset",
    "ادامو_داتاسيت_باتشيس": "adamo.Dataset.batches",
    "ادامو_داتاسيت_نتيجة": "adamo.Dataset.result",
    "ادامو_داتاسيت_نتيجة_اسينك": "adamo.Dataset.result_async",
    "ادامو_ديبث": "adamo.Depth",
    "ادامو_رد_نداء_سوبسكريبير": "adamo.CallbackSubscriber",
    "ادامو_رد_نداء_سوبسكريبير_أغلق": "adamo.CallbackSubscriber.close",
    "ادامو_روبوت": "adamo.Robot",
    "ادامو_روبوت_أغلق": "adamo.Robot.close",
    "ادامو_روبوت_إيقاف_ريكوردينج": "adamo.Robot.stop_recording",
    "ادامو_روبوت_اتاتش_اوديو": "adamo.Robot.attach_audio",
    "ادامو_روبوت_اتاتش_فيديو": "adamo.Robot.attach_video",
    "ادامو_روبوت_احذف_لياوت": "adamo.Robot.remove_layout",
    "ادامو_روبوت_اوديو": "adamo.Robot.audio",
    "ادامو_روبوت_اوديو_تراكس": "adamo.Robot.audio_tracks",
    "ادامو_روبوت_اوديو_ريسيفير": "adamo.Robot.audio_receiver",
    "ادامو_روبوت_بدء_ريكوردينج": "adamo.Robot.start_recording",
    "ادامو_روبوت_بلي_اوديو": "adamo.Robot.play_audio",
    "ادامو_روبوت_تاسك_رونير": "adamo.Robot.task_runner",
    "ادامو_روبوت_حالة_ستور": "adamo.Robot.state_store",
    "ادامو_روبوت_روس_كونترول_ستاتوس": "adamo.Robot.ros_control_status",
    "ادامو_روبوت_ريكورد_روس": "adamo.Robot.record_ros",
    "ادامو_روبوت_ريلي_رت": "adamo.Robot.relay_rtt",
    "ادامو_روبوت_سجل": "adamo.Robot.log",
    "ادامو_روبوت_سيند_رومبل": "adamo.Robot.send_rumble",
    "ادامو_روبوت_شغّل": "adamo.Robot.run",
    "ادامو_روبوت_شو_لياوت": "adamo.Robot.show_layout",
    "ادامو_روبوت_ضبط_لياوت": "adamo.Robot.set_layout",
    "ادامو_روبوت_عند": "adamo.Robot.on",
    "ادامو_روبوت_فيديو": "adamo.Robot.video",
    "ادامو_روبوت_كونترول_إحصاءات": "adamo.Robot.control_stats",
    "ادامو_روبوت_ميسور_رت": "adamo.Robot.measure_rtt",
    "ادامو_روبوت_واتش_لاتينسي": "adamo.Robot.watch_latency",
    "ادامو_روبوت_ينابل_روس_كونترول": "adamo.Robot.enable_ros_control",
    "ادامو_روبوت_ينفيرينك": "adamo.Robot.inference",
    "ادامو_روس_سوبسكريبتيون": "adamo.RosSubscription",
    "ادامو_روس_سوبسكريبتيون_إحصاءات": "adamo.RosSubscription.stats",
    "ادامو_روس_سوبسكريبتيون_ريكف": "adamo.RosSubscription.recv",
    "ادامو_روس_سيسيون": "adamo.RosSession",
    "ادامو_روس_سيسيون_أغلق": "adamo.RosSession.close",
    "ادامو_روس_سيسيون_بوبليش_كدر": "adamo.RosSession.publish_cdr",
    "ادامو_روس_سيسيون_تشيك_هيلث": "adamo.RosSession.check_health",
    "ادامو_روس_سيسيون_سوبسكريب": "adamo.RosSession.subscribe",
    "ادامو_روس_عينة": "adamo.RosSample",
    "ادامو_ريكوردينج": "adamo.Recording",
    "ادامو_ريكوردينج_معلومات": "adamo.RecordingInfo",
    "ادامو_ريكوردينج_نمط": "adamo.RecordingMode",
    "ادامو_ريكوردينجس": "adamo.Recordings",
    "ادامو_ريكوردينجس_اقرأ": "adamo.Recordings.read",
    "ادامو_ريكوردينجس_دونلود": "adamo.Recordings.download",
    "ادامو_ريكوردينجس_قائمة": "adamo.Recordings.list",
    "ادامو_ريكوردينجس_يكسبورت": "adamo.Recordings.export",
    "ادامو_ريكوردينجس_يكسبورت_اوديو": "adamo.Recordings.export_audio",
    "ادامو_ستيريو_لياوت": "adamo.StereoLayout",
    "ادامو_سوبسكريبير": "adamo.Subscriber",
    "ادامو_سوبسكريبير_أغلق": "adamo.Subscriber.close",
    "ادامو_سوبسكريبير_تري_ريكف": "adamo.Subscriber.try_recv",
    "ادامو_سوبسكريبير_ريكف": "adamo.Subscriber.recv",
    "ادامو_سيسيون": "adamo.Session",
    "ادامو_سيسيون_بوبليشير": "adamo.Session.publisher",
    "ادامو_سيسيون_بوت": "adamo.Session.put",
    "ادامو_سيسيون_ريلي_رت": "adamo.Session.relay_rtt",
    "ادامو_سيسيون_سوبسكريب": "adamo.Session.subscribe",
    "ادامو_سيسيون_ميسور_رت": "adamo.Session.measure_rtt",
    "ادامو_سيسيون_واتش_لاتينسي": "adamo.Session.watch_latency",
    "ادامو_عينة": "adamo.Sample",
    "ادامو_فاك_بلور": "adamo.FaceBlur",
    "ادامو_فرام_معدل": "adamo.FrameRate",
    "ادامو_فوروارد_باكوارد_اوتبوت": "adamo.ForwardBackwardOutput",
    "ادامو_فيديو_اوتبوت": "adamo.VideoOutput",
    "ادامو_فيديو_تراك": "adamo.VideoTrack",
    "ادامو_فيديو_تراك_أغلق": "adamo.VideoTrack.close",
    "ادامو_فيديو_تراك_سيند": "adamo.VideoTrack.send",
    "ادامو_فيديو_ريسيفير": "adamo.VideoReceiver",
    "ادامو_فيديو_ريسيفير_أغلق": "adamo.VideoReceiver.close",
    "ادامو_فيديو_ريسيفير_ريكف": "adamo.VideoReceiver.recv",
    "ادامو_فيديو_ريسيفير_ضبط_فيدباك_كونترول_ونير": "adamo.VideoReceiver.set_feedback_control_owner",
    "ادامو_فيديو_فرام": "adamo.VideoFrame",
    "ادامو_فيديو_يماج": "adamo.VideoImage",
    "ادامو_كلينت_سيسيون": "adamo.ClientSession",
    "ادامو_كلينت_سيسيون_أغلق": "adamo.ClientSession.close",
    "ادامو_كلينت_سيسيون_اناونك_كونترول": "adamo.ClientSession.announce_control",
    "ادامو_كلينت_سيسيون_اوديو_تراكس": "adamo.ClientSession.audio_tracks",
    "ادامو_كلينت_سيسيون_اوديو_ريسيفير": "adamo.ClientSession.audio_receiver",
    "ادامو_كلينت_سيسيون_بلي_اوديو": "adamo.ClientSession.play_audio",
    "ادامو_كلينت_سيسيون_بوبليشير": "adamo.ClientSession.publisher",
    "ادامو_كلينت_سيسيون_بوت": "adamo.ClientSession.put",
    "ادامو_كلينت_سيسيون_ريلي_رت": "adamo.ClientSession.relay_rtt",
    "ادامو_كلينت_سيسيون_سوبسكريب": "adamo.ClientSession.subscribe",
    "ادامو_كلينت_سيسيون_ضبط_اكسيس_توكين": "adamo.ClientSession.set_access_token",
    "ادامو_كلينت_سيسيون_فابريك_نو_وس": "adamo.ClientSession.fabric_now_us",
    "ادامو_كلينت_سيسيون_فيديو_ريسيفير": "adamo.ClientSession.video_receiver",
    "ادامو_كلينت_سيسيون_ميسور_رت": "adamo.ClientSession.measure_rtt",
    "ادامو_كلينت_سيسيون_واتش_لاتينسي": "adamo.ClientSession.watch_latency",
    "ادامو_كونترول_اناونسيمينت": "adamo.ControlAnnouncement",
    "ادامو_كونترول_اناونسيمينت_أغلق": "adamo.ControlAnnouncement.close",
    "ادامو_كونترول_عينة": "adamo.ControlSample",
    "ادامو_كونترولير_ماسك": "adamo.ControllerMask",
    "ادامو_معدل": "adamo.Rate",
    "ادامو_معدل_نوم": "adamo.Rate.sleep",
    "ادامو_موديل_ويغتس": "adamo.ModelWeights",
    "ادامو_يكسبورت_تشيك": "adamo.export.check",
    "ادامو_يكسبورت_توبيك_من": "adamo.export.topic_of",
    "ادامو_يكسبورت_ستروكت": "adamo.export.Struct",
    "ادامو_يكسبورت_سيليكتيد": "adamo.export.selected",
    "ادامو_يكسبورت_مفاتيح": "adamo.export.keys",
    "ادامو_يكسبورت_هل_جسون": "adamo.export.is_json",
    "ادامو_يكسبورت_هل_راو": "adamo.export.is_raw",
    "ادامو_يكسبورت_هل_كامل_رقم": "adamo.export.is_whole_number",
    "ادامو_يكسبورت_ونديكودابل": "adamo.export.undecodable",
    "ادامو_يكسبورت_ونديكودابل_خطأ": "adamo.export.undecodable_error",
    "ادامو_يكسبورت_يجنور_ريسون": "adamo.export.ignore_reason",
    "ادامو_يكسبورت_يجنوريد_أسطر": "adamo.export.ignored_lines",
    "ادامو_يكسبورت_يجنوريد_وارنينج": "adamo.export.ignored_warning",
    "ادامو_يكسبورت_يكسبورت": "adamo.export.Export",
    "ادامو_يكسبورت_يكسبورت_2": "adamo.export.export",
    "ادامو_يكسبورت_يكسبورت_ريكويست": "adamo.export.export_request",
    "ادامو_ينفيرينك": "adamo.Inference",
    "ادامو_ينفيرينك_إيقاف": "adamo.Inference.stop",
    "ادامو_ينفيرينك_انتظار": "adamo.Inference.wait",
    "ادامو_ينفيرينك_ستاتوس": "adamo.Inference.status",
    "ادامو_ينفيرينك_ضبط_تاسك": "adamo.Inference.set_task",
    "ادامو_ينكودير_سيليكتيون_خطأ": "adamo.EncoderSelectionError",
    "ادامو_ينكودير_ليبراري_خطأ": "adamo.EncoderLibraryError",
}

ADAMO_CONSTS = {
    "ادامو_إحصاءات_TYPE_تشيكينج": "adamo.stats.TYPE_CHECKING",
    "ادامو_إحصاءات_ريجيم_ديجرادينج": "adamo.stats.Regime.DEGRADING",
    "ادامو_إحصاءات_ريجيم_ريكوفيرينج": "adamo.stats.Regime.RECOVERING",
    "ادامو_إحصاءات_ريجيم_ستابل": "adamo.stats.Regime.STABLE",
    "ادامو_إحصاءات_ريجيم_فولاتيل": "adamo.stats.Regime.VOLATILE",
}

IMPORT_MODULES = ['adamo', 'adamo.export', 'adamo.stats', 'adamo.training']
IMPORT_CHECK = r"(?<![\w.])(?:adamo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADAMO_HELP = [
    "# adamo - مكتبة adamo للغة APL",
]

_ADAMO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adamo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADAMO_CONSTS:
        return ADAMO_CONSTS[word]
    if word in ADAMO_FUNCS:
        return ADAMO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADAMO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADAMO_TOKEN.sub(_adamo_replace, text)
