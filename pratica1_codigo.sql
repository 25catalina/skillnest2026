-- MySQL Workbench Forward Engineering

SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;
SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';

-- -----------------------------------------------------
-- Schema practica_1
-- -----------------------------------------------------

-- -----------------------------------------------------
-- Schema practica_1
-- -----------------------------------------------------
CREATE SCHEMA IF NOT EXISTS `practica_1` DEFAULT CHARACTER SET utf8 ;
USE `practica_1` ;

-- -----------------------------------------------------
-- Table `practica_1`.`usuarios`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `practica_1`.`usuarios` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `nombre` VARCHAR(45) NULL,
  ` email` VARCHAR(45) NULL,
  `apellido` VARCHAR(45) NULL,
  `contrasenia` VARCHAR(8) NULL,
  `created_at` DATETIME NULL,
  `updated_at` DATETIME NULL,
  PRIMARY KEY (`id`))
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `practica_1`.`recetas`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `practica_1`.`recetas` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `nombre` VARCHAR(45) NULL,
  `categoria` VARCHAR(45) NULL,
  `instruccione` VARCHAR(45) NULL,
  `created_at` DATETIME NULL,
  `updated_at` DATETIME NULL,
  `fecha` DATETIME NULL,
  `usuarios_id` INT NOT NULL,
  PRIMARY KEY (`id`, `usuarios_id`),
  INDEX `fk_recetas_usuarios1_idx` (`usuarios_id` ASC) VISIBLE,
  CONSTRAINT `fk_recetas_usuarios1`
    FOREIGN KEY (`usuarios_id`)
    REFERENCES `practica_1`.`usuarios` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `practica_1`.`comentarios`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `practica_1`.`comentarios` (
  `usuario_id` INT NOT NULL,
  `receta_id` INT NOT NULL,
  PRIMARY KEY (`usuario_id`, `receta_id`),
  INDEX `fk_usuarios_has_recetas_recetas1_idx` (`receta_id` ASC) VISIBLE,
  INDEX `fk_usuarios_has_recetas_usuarios_idx` (`usuario_id` ASC) VISIBLE,
  CONSTRAINT `fk_usuarios_has_recetas_usuarios`
    FOREIGN KEY (`usuario_id`)
    REFERENCES `practica_1`.`usuarios` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION,
  CONSTRAINT `fk_usuarios_has_recetas_recetas1`
    FOREIGN KEY (`receta_id`)
    REFERENCES `practica_1`.`recetas` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


SET SQL_MODE=@OLD_SQL_MODE;
SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;
