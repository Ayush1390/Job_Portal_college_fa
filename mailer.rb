# require 'mail'
# require 'mysql2'

# class JobPortalMailer
#   def initialize
#     Mail.defaults do
#       delivery_method :smtp, {
#         address: 'smtp.gmail.com',
#         port: 587,
#         user_name: 'ayushpatil.patil10@gmail.com',
#         password: 'hakt nznw tiqm sviz',
#         authentication: 'plain',
#         enable_starttls_auto: true
#       }
#     end
#   end

#   def send_mail(to:, subject:, body:)
#     Mail.deliver do
#       from    'ayushpatil.patil10@gmail.com'
#       to      to
#       subject subject
#       body    body
#     end
#     true
#   end

#   def notify_status_update(application_id, status)
#     client = Mysql2::Client.new(
#       host: "localhost",
#       username: "root",
#       password: "",
#       database: "job_portal"
#     )

#     result = client.query("SELECT a.*, j.title, j.description, u.email, u.username 
#                           FROM applications a
#                           JOIN jobs j ON a.job_id = j.id 
#                           JOIN users u ON a.user_id = u.id 
#                           WHERE a.id = #{client.escape(application_id.to_s)}")
#     application = result.first
#     return false if application.nil?

#     status_messages = {
#       'pending' => 'is currently under review',
#       'shortlisted' => 'has been shortlisted',
#       'rejected' => 'was not selected for further consideration'
#     }

#     email_body = <<~BODY
#       Dear #{application['username']},

#       This is regarding your application for the #{application['title']} position.

#       We would like to inform you that your application #{status_messages[status]}.

#       Position: #{application['title']}
#       Current Status: #{status}

#       #{status == 'shortlisted' ? 'We will contact you soon with further details.' : 'Thank you for your interest in our organization.'}

#       Best regards,
#       Recruitment Team
#     BODY

#     send_mail(
#       to: application['email'],
#       subject: "Status Update: Your application for #{application['title']}",
#       body: email_body
#     )
#   ensure
#     client&.close
#   end
# end