<?php
require_once 'config.php';
session_start();

if (!isset($_SESSION['user_id']) || $_SESSION['role'] !== 'jobseeker') {
    header("Location: login.php");
    exit();
}

if (!isset($_GET['job_id'])) {
    header("Location: dashboard.php");
    exit();
}

$job_id = $_GET['job_id'];
$user_id = $_SESSION['user_id'];

// Get job details
$stmt = $pdo->prepare("SELECT jobs.*, users.username as recruiter_name 
                      FROM jobs 
                      JOIN users ON jobs.recruiter_id = users.id 
                      WHERE jobs.id = ?");
$stmt->execute([$job_id]);
$job = $stmt->fetch();

if (!$job) {
    header("Location: dashboard.php");
    exit();
}

// Check if already applied
$stmt = $pdo->prepare("SELECT COUNT(*) FROM applications WHERE job_id = ? AND user_id = ?");
$stmt->execute([$job_id, $user_id]);
$already_applied = $stmt->fetchColumn() > 0;

$errors = [];

// Send email notification to recruiter using Ruby mailer
if ($_SERVER['REQUEST_METHOD'] === 'POST' && empty($errors)) {
    $cmd = sprintf('ruby -r "%s/mailer.rb" -e "JobPortalMailer.new.send_application_notification(%d)"', __DIR__, $application_id);
    exec($cmd);
}
if ($_SERVER['REQUEST_METHOD'] === 'POST' && !$already_applied) {
    // Handle file upload
    if (isset($_FILES['resume']) && $_FILES['resume']['error'] === UPLOAD_ERR_OK) {
        $file_info = pathinfo($_FILES['resume']['name']);
        $extension = strtolower($file_info['extension']);
        
        // Validate file type
        $allowed_types = ['pdf', 'doc', 'docx'];
        if (!in_array($extension, $allowed_types)) {
            $errors[] = "Invalid file type. Only PDF and DOC files are allowed.";
        } else {
            // Create uploads directory if it doesn't exist
            $upload_dir = __DIR__ . '/uploads/';
            if (!file_exists($upload_dir)) {
                mkdir($upload_dir, 0777, true);
            }

            // Generate unique filename
            $filename = uniqid() . '_' . $user_id . '.' . $extension;
            $filepath = $upload_dir . $filename;

            if (move_uploaded_file($_FILES['resume']['tmp_name'], $filepath)) {
                $cover_letter = trim($_POST['cover_letter']);
                
                $stmt = $pdo->prepare("INSERT INTO applications (job_id, user_id, resume_path, cover_letter) VALUES (?, ?, ?, ?)");
                try {
                    $stmt->execute([$job_id, $user_id, $filename, $cover_letter]);
                    header("Location: dashboard.php");
                    exit();
                } catch(PDOException $e) {
                    $errors[] = "Failed to submit application. Please try again.";
                    // Delete uploaded file if application insertion fails
                    unlink($filepath);
                }
            } else {
                $errors[] = "Failed to upload resume. Please try again.";
            }
        }
    } else {
        $errors[] = "Please upload your resume.";
    }
}
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Apply for Job - Job Portal</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { padding-top: 70px; }
        .form-card {
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }
    </style>
</head>
<body>
    <?php include 'navbar.php'; ?>

    <div class="container">
        <div class="row justify-content-center">
            <div class="col-md-8">
                <div class="card form-card">
                    <div class="card-header">
                        <h3>Apply for Job</h3>
                    </div>
                    <div class="card-body">
                        <div class="job-details mb-4">
                            <h4><?php echo htmlspecialchars($job['title']); ?></h4>
                            <p class="text-muted">Posted by: <?php echo htmlspecialchars($job['recruiter_name']); ?></p>
                            <p><?php echo nl2br(htmlspecialchars($job['description'])); ?></p>
                            <hr>
                        </div>

                        <?php if ($already_applied): ?>
                            <div class="alert alert-info">
                                You have already applied for this job.
                                <a href="dashboard.php" class="btn btn-primary mt-2">Return to Dashboard</a>
                            </div>
                        <?php else: ?>
                            <?php if (!empty($errors)): ?>
                                <div class="alert alert-danger">
                                    <?php foreach($errors as $error): ?>
                                        <p class="mb-0"><?php echo $error; ?></p>
                                    <?php endforeach; ?>
                                </div>
                            <?php endif; ?>

                            <form method="POST" action="" enctype="multipart/form-data">
                                <div class="mb-3">
                                    <label for="resume" class="form-label">Upload Resume (PDF, DOC, DOCX)</label>
                                    <input type="file" class="form-control" id="resume" name="resume" accept=".pdf,.doc,.docx" required>
                                </div>
                                <div class="mb-3">
                                    <label for="cover_letter" class="form-label">Cover Letter</label>
                                    <textarea class="form-control" id="cover_letter" name="cover_letter" rows="5" placeholder="Write a brief cover letter explaining why you're a good fit for this position..."></textarea>
                                </div>
                                <div class="d-grid gap-2">
                                    <button type="submit" class="btn btn-primary">Submit Application</button>
                                    <a href="dashboard.php" class="btn btn-outline-secondary">Cancel</a>
                                </div>
                            </form>
                        <?php endif; ?>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>