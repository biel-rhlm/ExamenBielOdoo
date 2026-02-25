from odoo import models, fields, api

# ej 1.1 
class AcademyCourse(models.Model):
    _name = 'academy.course'
    _description = 'Academy Course'
    _order = 'name'

    name = fields.Char(string='Name', required=True)
    duration = fields.Integer(string='Duration (hours)')
    category = fields.Selection(
        [
            ('online', 'Online'),
            ('presencial', 'Presencial')
        ],
        string='Category'
    )
    max_students = fields.Integer(string='Max Students')
    enrollment_ids = fields.One2many(
        'academy.enrollment',
        'course_id',
        string='Enrollments'
    )

    _sql_constraints = [
        ('unique_course_name',
         'unique(name)',
         'El nombre del curso debe ser unico.')
    ]

  # ej 3.1
    available_seats = fields.Integer(
        string='Available Seats',
        compute='_compute_available_seats',
        store=False
    )

    @api.depends('max_students', 'enrollment_ids.state')
    def _compute_available_seats(self):
        for record in self:
            confirmed = record.enrollment_ids.filtered(
                lambda e: e.state == 'confirmed'
            )
            record.available_seats = record.max_students - len(confirmed)

#Justifica por escrito los campos de dependencia elegidos:
#  Los campos de dependencia elegidos son max_students y 
# enrollment_ids.state ya que en max_students puede llegar a cambiar el 
# número máximo de plazas del curso, por lo tanto, se tendria que 
# recalcular de nuevo si eso cambia. En el caso de enrollment_ids.state, 
# cuenta las matrículas en estado confirmed, por tanto si eso cambia 
# no se podria usar esa matrícula, lo cual hace que sea una dependecia. 


class AcademyEnrollment(models.Model):
    _name = 'academy.enrollment'
    _description = 'Academy Enrollment'
    _order = 'enrollment_date'

    student_name = fields.Char(string='Student Name', required=True)
    enrollment_date = fields.Date(
        string='Enrollment Date',
        default=fields.Date.today
    )
    course_id = fields.Many2one(
        'academy.course',
        string='Course',
        ondelete='cascade'
    )
    state = fields.Selection(
        [
            ('draft', 'Draft'),
            ('confirmed', 'Confirmed'),
            ('cancelled', 'Cancelled')
        ],
        string='State',
        default='draft'
    )

    # ej 3.2
    def name_get(self):
        result = []
        for record in self:
            name = f"[{record.course_id.name}] - {record.student_name}"
            result.append((record.id, name))
        return result