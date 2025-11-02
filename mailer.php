<?php
require 'vendor/autoload.php';

use PHPMailer\PHPMailer\PHPMailer;
use PHPMailer\PHPMailer\SMTP;
use PHPMailer\PHPMailer\Exception;

class JobPortalMailer {
    private $from_email = 'ayushpatil.patil10@gmail.com';
    private $password = 'hakt nznw tiqm sviz';
    private $smtp_host = 'smtp.gmail.com';
    private $smtp_port = 587;

    public function notify_status_update($application_id, $status) {
        global $pdo;

        $stmt = $pdo->prepare("SELECT a.*, j.title, j.description, u.email, u.username 
                              FROM applications a
                              JOIN jobs j ON a.job_id = j.id 
                              JOIN users u ON a.user_id = u.id 
                              WHERE a.id = ?");
        $stmt->execute([$application_id]);
        $application = $stmt->fetch();

        if (!$application) {
            return false;
        }

        $status_messages = [
            'pending' => 'is currently under review',
            'shortlisted' => 'has been shortlisted',
            'rejected' => 'was not selected for further consideration'
        ];

        $email_body = "Dear {$application['username']},\n\n";
        $email_body .= "This is regarding your application for the {$application['title']} position.\n\n";
        $email_body .= "We would like to inform you that your application {$status_messages[$status]}.\n\n";
        $email_body .= "Position: {$application['title']}\n";
        $email_body .= "Current Status: {$status}\n\n";
        $email_body .= $status == 'shortlisted' ? 
            "We will contact you soon with further details.\n\n" : 
            "Thank you for your interest in our organization.\n\n";
        $email_body .= "Best regards,\nRecruitment Team";

        $subject = "Status Update: Your application for {$application['title']}";

        try {
            $mail = new PHPMailer(true);
            $mail->isSMTP();
            $mail->SMTPDebug = 0;
            $mail->Host = $this->smtp_host;
            $mail->SMTPAuth = true;
            $mail->Username = $this->from_email;
            $mail->Password = $this->password;
            $mail->SMTPSecure = PHPMailer::ENCRYPTION_STARTTLS;
            $mail->Port = $this->smtp_port;

            $mail->setFrom($this->from_email);
            $mail->addAddress($application['email']);
            $mail->Subject = $subject;
            $mail->Body = $email_body;

            return $mail->send();
        } catch (Exception $e) {
            error_log("Email sending failed: " . $e->getMessage());
            return false;
        }
    }
}