from slg_course_kit.course_notes import WELCOME


def get_context(context):
	context.no_cache = 1
	context.welcome = WELCOME
