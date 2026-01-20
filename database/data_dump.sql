-- MySQL dump 10.13  Distrib 8.0.42, for Win64 (x86_64)
--
-- Host: 127.0.0.1    Database: expertsystem_database
-- ------------------------------------------------------
-- Server version	8.4.3

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `diagnose_history`
--

DROP TABLE IF EXISTS `diagnose_history`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `diagnose_history` (
  `id` int NOT NULL AUTO_INCREMENT,
  `patient_name` varchar(100) DEFAULT NULL,
  `patient_age` int DEFAULT NULL,
  `patient_gender` varchar(20) DEFAULT NULL,
  `illness_id` int NOT NULL,
  `score` float NOT NULL,
  `risk_level` varchar(20) NOT NULL,
  `created_at` datetime DEFAULT NULL,
  `user_id` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `illness_id` (`illness_id`),
  CONSTRAINT `diagnose_history_ibfk_1` FOREIGN KEY (`illness_id`) REFERENCES `illnesses` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=31 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `diagnose_history`
--

LOCK TABLES `diagnose_history` WRITE;
/*!40000 ALTER TABLE `diagnose_history` DISABLE KEYS */;
INSERT INTO `diagnose_history` VALUES (24,'រីតា',20,'Female',3,0.87,'High','2026-01-19 10:41:48',3),(25,'រីតា',20,'Female',4,1,'High','2026-01-19 10:45:28',3),(26,'រីតា',20,'Female',4,1,'High','2026-01-19 10:55:49',3),(28,'លី​ បញ្ញា',20,'Male',3,0,'Low','2026-01-19 13:24:14',4),(29,'លី​ បញ្ញា',20,'Male',4,0.26,'Low','2026-01-19 13:28:08',4),(30,'ធីតា',20,'Female',2,0.46,'Medium','2026-01-19 14:42:04',1);
/*!40000 ALTER TABLE `diagnose_history` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `illnesses`
--

DROP TABLE IF EXISTS `illnesses`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `illnesses` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name_en` varchar(100) NOT NULL,
  `name_kh` varchar(100) NOT NULL,
  `icon_class` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `illnesses`
--

LOCK TABLES `illnesses` WRITE;
/*!40000 ALTER TABLE `illnesses` DISABLE KEYS */;
INSERT INTO `illnesses` VALUES (1,'Hypertension','លើសឈាម','fas fa-heartbeat'),(2,'Throat Problems','បញ្ហាបំពង់ក','fas fa-head-side-cough'),(3,'Low Vision','ការមើលឃើញចុះខ្សោយ','fas fa-low-vision'),(4,'Tooth Problems','បញ្ហាធ្មេញ','fas fa-tooth'),(5,'Acute Abdominal Pain','ឈឺពោះស្រួចស្រាវ','fas fa-procedures');
/*!40000 ALTER TABLE `illnesses` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `rules`
--

DROP TABLE IF EXISTS `rules`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `rules` (
  `id` int NOT NULL AUTO_INCREMENT,
  `illness_id` int NOT NULL,
  `symptom_id` int NOT NULL,
  `weight` float NOT NULL,
  PRIMARY KEY (`id`),
  KEY `illness_id` (`illness_id`),
  KEY `symptom_id` (`symptom_id`),
  CONSTRAINT `rules_ibfk_1` FOREIGN KEY (`illness_id`) REFERENCES `illnesses` (`id`),
  CONSTRAINT `rules_ibfk_2` FOREIGN KEY (`symptom_id`) REFERENCES `symptoms` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=36 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `rules`
--

LOCK TABLES `rules` WRITE;
/*!40000 ALTER TABLE `rules` DISABLE KEYS */;
INSERT INTO `rules` VALUES (11,2,12,0.3),(12,2,13,0.6),(13,2,14,1),(14,2,15,0.5),(15,2,16,0.4),(16,1,17,0.4),(17,1,18,0.9),(18,1,19,0.8),(19,1,20,0.5),(20,1,21,0.3),(21,3,22,0.9),(22,3,23,0.6),(23,3,26,0.4),(24,3,24,0.5),(25,3,25,0.7),(26,4,27,0.5),(27,4,28,0.8),(28,4,29,0.7),(29,4,30,0.4),(30,4,31,1),(31,5,32,0.9),(32,5,33,0.7),(33,5,34,0.5),(34,5,35,0.3),(35,5,36,0.7);
/*!40000 ALTER TABLE `rules` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `symptoms`
--

DROP TABLE IF EXISTS `symptoms`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `symptoms` (
  `id` int NOT NULL AUTO_INCREMENT,
  `symptom_en` varchar(255) NOT NULL,
  `symptom_kh` varchar(255) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=37 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `symptoms`
--

LOCK TABLES `symptoms` WRITE;
/*!40000 ALTER TABLE `symptoms` DISABLE KEYS */;
INSERT INTO `symptoms` VALUES (12,'Do you have sore throat?','តើអ្នកមានបញ្ហាឈឺបំពង់កទេ?'),(13,'Do you have difficulty swallowing?','តើអ្នកពិបាកលេប ឬឈឺពេលលេបទេ?'),(14,'Do you have white patches on tonsils?','តើអ្នកមានបន្ទះសៗលើក្រពេញទាល់ស៊ីលទេ?'),(15,'Do you have swollen lymph nodes?','តើអ្នកមានការហើមក្រពេញនៅតំបន់កទេ?'),(16,'Do you have fever and chills?','តើអ្នកមានគ្រុនក្តៅ និងគ្រុនរងារទេ?'),(17,'Do you have severe persistent headache?','តើអ្នកមានការឈឺក្បាលខ្លាំងជាប់រហូតទេ?'),(18,'Do you have chest pain or palpitations','តើមានការឈឺទ្រូង ឬបេះដូងលោតញាប់ទេ?'),(19,'Do you have shortness of breath?','តើអ្នកពិបាកដកដង្ហើម ឬថប់ៗដង្ហើមទេ?'),(20,'Do you have vision changes or blurring?','តើអ្នកមាកអាកា​រៈស្រវាំងភ្នែក ឬមើលមិនច្បាស់ទេ?'),(21,'Do you have nosebleed?','តើអ្នកមានហូរឈាមច្រមុះទេ?'),(22,'Do you have blurred vision at distance?','តើអ្នកមើលទៅឆ្ងាយស្រពិចស្រពិលទេ?'),(23,'Do you squinting to see clearly?','តើអ្នកមើលអ្វីមួយត្រូវត្បិតភ្នែកទេ?'),(24,'Do you need brighter light?','តើអ្នកត្រូវការបន្លឺខ្លាំងទើបមើលឃើញទេ?'),(25,'Do you have difficulty reading small print?','តើអ្នកពិបាកអានអក្សរតូចៗទេ?'),(26,'Do you have headaches or eye strain?','តើអ្នកឈឺក្បាល ឬហត់ភ្នែកទេ?'),(27,'Do you sensitivity to cold/hot?','តើអ្នកស្រៀវធ្មេញជាមួយរបស់ត្រជាក់/ក្ដៅទេ?'),(28,'Do you continuous toothache?','តើអ្នកឈឺធ្មេញខ្លាំងរហូតទេ?'),(29,'Do you have swelling in the gums?','តើអ្នកហើម ឬហូរឈាមអញ្ចាញធ្មេញទេ?'),(30,'Do you have bad breath?','តើអ្នកមានក្លិនមាត់ទេ?'),(31,'Do you have holes or pits in teeth?','តើអ្នកមានរន្ធ ឬប្រហោងក្នុងធ្មេញទេ?'),(32,'Do you have sharp localized pain?','តើអ្នកឈឺពោះចុកខ្លាំងមួយកន្លែងទេ?'),(33,'Do you have nausea and vomiting?','តើអ្នកចង្អោរ និងក្អួតទេ?'),(34,'Do you have abdominal bloating?','តើអ្នកហើមពោះ ឬតឹងពោះខ្លាំងទេ?'),(35,'Do you have loss of appetite?','តើអ្នកអត់ឃ្លានអាហារទេ?'),(36,'Do you have fever with stomach pain?','តើអ្នកមានគ្រុនក្ដៅរួមជាមួយការឈឺពោះទេ?');
/*!40000 ALTER TABLE `symptoms` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(80) NOT NULL,
  `email` varchar(120) DEFAULT NULL,
  `full_name` varchar(120) NOT NULL,
  `password_hash` varchar(255) NOT NULL,
  `is_active` tinyint(1) DEFAULT NULL,
  `created_at` datetime DEFAULT NULL,
  `is_admin` tinyint(1) DEFAULT '0',
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
INSERT INTO `users` VALUES (1,'admin','admin@medexpert.com','Medical Admin','pbkdf2:sha256:600000$c9WSoenjQ2WVLc9u$c126b0cc7b9c16d4544a0a38dfba1b2148ce42fc45650ed7f86cba500adcb413',1,'2026-01-06 06:09:02',1),(3,'RIta','rita123@gmail.com','Rita','pbkdf2:sha256:600000$zS9YNjKzW0FDipJM$4f3057659da7eac25fb3e0d3bee875f1d7ad61f6ebf1eff114594433f849d1ec',1,'2026-01-06 11:09:22',0),(4,'Panha',NULL,'Ly Panha','pbkdf2:sha256:600000$nO6U2q1TElfI6KMT$f083b589271f85c294f10f069cb77183d3d470fd8d69448636843abde2da0d19',1,'2026-01-19 13:22:23',0);
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-01-20 21:33:23
