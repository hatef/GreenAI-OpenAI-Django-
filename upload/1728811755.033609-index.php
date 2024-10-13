<?php 

include 'vendor/autoload.php';


use App\SQLiteConnection;
use App\DatabaseManager;
use Model\Content;

$sqlitec = new SQLiteConnection();
$content = new Content($sqlitec->connect());
$content->content_id = "4";
$content->title = "New post";

$content->content = "New content";
$content->user_id = 6;
$content->created_at = "";
$content->modified_at = "";



var_dump($content->save());