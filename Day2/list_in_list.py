infra1 = ['Linux','bash','root','16Gb-RAM','i5']
infra2 = ['OL5','KSH','userA','16Gb-RAM','i3']
infra3 = ['OL6','TCSH','userB','8Gb-RAM','i7','550GB-SSD']
infra4 = ['DEB15','/bin/bash','admin','16Gb-RAM','i7','systemD']
infra = [ infra1,infra2,infra3,infra4]
infra[1][3] = '16Gb-RAM'
infra[2].append('550GB SSD')
infra.append(['DEB15','/bin/bash','admin','16Gb-RAM','i7','systemD'])
print(infra)
