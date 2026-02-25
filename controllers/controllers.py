from odoo import http
from odoo.http import request

# ej 3.3
class AcademyController(http.Controller):

    @http.route('/academy/courses', type='http', auth='public', website=True)
    def academy_courses(self, **kwargs):

        courses = request.env['academy.course'].sudo().search([])
        result = "Course Catalog:\n\n"

        for course in courses:
            result += f"- {course.name}\n"

        return request.make_response(
            result,
            headers=[('Content-Type', 'text/plain')]
        )