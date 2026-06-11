VAGRANTFILE_API_VERSION = "2"
ENV['VAGRANT_SERVER_URL'] = 'http://vagrant.elab.pro'

Vagrant.configure(VAGRANTFILE_API_VERSION) do |config|
  #config.vm.provider = 'virtualbox'
  config.vm.define "rmq01" do | n1 |
    n1.vm.box= 'ubuntu/jammy64'
    n1.vm.host_name = "rmq01"
    n1.vm.network "private_network", ip: "192.168.56.10"
    
      n1.vm.provider :virtualbox do |res|
        res.customize ["modifyvm", :id, "--cpus", "2"]
        res.customize ["modifyvm", :id, "--memory", "5000"]
      end
  end
    
  config.vm.provision "ansible" do |ansible|
    
    ansible.groups = {
      "rmq-servers" => ["rmq01", "rmq02" ]
    }
    ansible.playbook = "playbook.yml"
    ansible.compatibility_mode = "2.0" 
  end

end