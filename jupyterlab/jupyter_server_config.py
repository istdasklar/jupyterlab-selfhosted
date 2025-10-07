import sys
sys.path.append('/home/jovyan')

from header_identity_provider import HeaderIdentityProvider

c.ServerApp.identity_provider_class = HeaderIdentityProvider