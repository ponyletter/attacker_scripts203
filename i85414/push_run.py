import sys,paramiko,os
H="204.44.67.184"; U="root"; P="rootsugar"
loc=sys.argv[1]; remote="/root/i85414/"+os.path.basename(loc)
c=paramiko.SSHClient(); c.set_missing_host_key_policy(paramiko.AutoAddPolicy())
c.connect(H,username=U,password=P,timeout=15,banner_timeout=20,auth_timeout=20,allow_agent=False,look_for_keys=False)
c.exec_command("mkdir -p /root/i85414")[1].channel.recv_exit_status()
sf=c.open_sftp(); sf.put(loc,remote); sf.close()
cmd=sys.argv[2] if len(sys.argv)>2 else "bash "+remote
_,o,e=c.exec_command(cmd,timeout=900)
sys.stdout.write(o.read().decode('utf-8','replace'))
sys.stdout.write("\n--STDERR--\n"+e.read().decode('utf-8','replace')[:3000])
c.close()
