<?php
require_once 'config.php';
session_start();

if (!isset($_SESSION['user_id']) || $_SESSION['role'] !== 'recruiter') {
    header("Location: login.php");
    exit();
}

if (!isset($_GET['id'])) {
    header("Location: dashboard.php");
    exit();
}

$application_id = $_GET['id'];
$recruiter_id = $_SESSION['user_id'];

// Get application details with job and applicant information
$stmt = $pdo->prepare("SELECT applications.*, 
                              jobs.title as job_title, 
                              jobs.recruiter_id,
                              users.username as applicant_name,
                              users.email as applicant_email
                      FROM applications 
                      JOIN jobs ON applications.job_id = jobs.id 
                      JOIN users ON applications.user_id = users.id 
                      WHERE applications.id = ? AND jobs.recruiter_id = ?");
$stmt->execute([$application_id, $recruiter_id]);
$application = $stmt->fetch();

if (!$application) {
    header("Location: dashboard.php");
    exit();
}

// Handle status update
if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['status'])) {
    $new_status = $_POST['status'];
    if (in_array($new_status, ['pending', 'shortlisted', 'rejected'])) {
        $stmt = $pdo->prepare("UPDATE applications SET status = ? WHERE id = ?");
        $stmt->execute([$new_status, $application_id]);
        $application['status'] = $new_status;

        // Send email notification using PHP mailer
        // require_once 'mailer.php';
        // $mailer = new JobPortalMailer();
        
        // if ($mailer->notify_status_update($application_id, $new_status)) {
        //     $_SESSION['message'] = 'Status updated and notification email sent successfully!';
        //     $_SESSION['alert_type'] = 'success';
        // } else {
        //     error_log("Email notification failed for application ID: " . $application_id);
        //     $_SESSION['message'] = 'Status updated but failed to send notification email.';
        //     $_SESSION['alert_type'] = 'warning';
        // }
    }
}
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>View Application - Job Portal</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { padding-top: 70px; }
        .application-card {
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }
        .status-badge {
            font-size: 1em;
            padding: 8px 15px;
        }
    </style>
</head>
<body>
    <?php include 'navbar.php'; ?>
    
    <?php if (isset($_SESSION['message'])): ?>
    <div class="container mt-3">
        <div class="alert alert-<?php echo isset($_SESSION['alert_type']) ? $_SESSION['alert_type'] : 'info'; ?> alert-dismissible fade show" role="alert">
            <?php 
            echo $_SESSION['message'];
            unset($_SESSION['message']);
            unset($_SESSION['alert_type']);
            ?>
            <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
        </div>
    </div>
    <?php endif; ?>

    <div class="container">
        <div class="row justify-content-center">
            <div class="col-md-8">
                <div class="card application-card">
                    <div class="card-header d-flex justify-content-between align-items-center">
                        <h3>Application Details</h3>
                        <span class="badge bg-<?php echo $application['status'] === 'pending' ? 'warning' : ($application['status'] === 'shortlisted' ? 'success' : 'danger'); ?> status-badge">
                            <?php echo ucfirst($application['status']); ?>
                        </span>
                    </div>
                    <div class="card-body">
                        <div class="mb-4">
                            <h4>Job Information</h4>
                            <p class="mb-1"><strong>Position:</strong> <?php echo htmlspecialchars($application['job_title']); ?></p>
                        </div>

                        <div class="mb-4">
                            <h4>Applicant Information</h4>
                            <p class="mb-1"><strong>Name:</strong> <?php echo htmlspecialchars($application['applicant_name']); ?></p>
                            <p class="mb-1"><strong>Email:</strong> <?php echo htmlspecialchars($application['applicant_email']); ?></p>
                            <p class="mb-1"><strong>Applied on:</strong> <?php echo date('F d, Y', strtotime($application['created_at'])); ?></p>
                        </div>

                        <div class="mb-4">
                            <h4>Cover Letter</h4>
                            <div class="border rounded p-3 bg-light">
                                <?php echo nl2br(htmlspecialchars($application['cover_letter'])); ?>
                            </div>
                        </div>

                        <div class="mb-4">
                            <h4>Resume</h4>
                            <a href="uploads/<?php echo htmlspecialchars($application['resume_path']); ?>" class="btn btn-outline-primary" target="_blank">
                                View Resume
                            </a>
                        </div>

                        <div class="mb-4">
                            <h4>Update Application Status</h4>
                            <form method="POST" action="" class="d-flex gap-2">
                                <select name="status" class="form-select">
                                    <option value="pending" <?php echo $application['status'] === 'pending' ? 'selected' : ''; ?>>Pending</option>
                                    <option value="shortlisted" <?php echo $application['status'] === 'shortlisted' ? 'selected' : ''; ?>>Shortlisted</option>
                                    <option value="rejected" <?php echo $application['status'] === 'rejected' ? 'selected' : ''; ?>>Rejected</option>
                                </select>
                                <button type="submit" class="btn btn-primary">Update Status</button>
                            </form>
                        </div>

                        <div class="d-flex justify-content-end">
                            <a href="dashboard.php" class="btn btn-outline-secondary">Back to Dashboard</a>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>