-- account_peppol_edi_mode -> Test
UPDATE ir_config_parameter
   SET value = 'test'
 WHERE key = 'account_peppol.edi.mode';

-- Delete mail servers and add mail trap as default
DELETE FROM ir_mail_server;

insert into ir_mail_server (name, smtp_host, smtp_port, smtp_authentication, smtp_user, smtp_pass, sequence, create_uid, create_date, write_uid, write_date,smtp_encryption)
values ('Mailtrap', 'sandbox.smtp.mailtrap.io', '465', 'user', 'a0c4ff15cffa91', 'eafb8879a27ebd', 1, 1, now(), 1, now(), 'none');
