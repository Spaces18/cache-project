Name:           cache-api
Version:        1.0.0
Release:        1%{?dist}
Summary:        Flask caching proxy for the cache
License:        LicenseRef-Proprietary
BuildArch:      noarch

Source0:        cache-api.py
Source1:        cache-api.service

BuildRequires:  systemd-rpm-macros

Requires:       python3
Requires:       python3-flask
Requires:       python3-redis
Requires:       python3-requests
Requires:       python3-pyyaml
Requires(post): shadow-utils
Requires(post): systemd
Requires(preun): systemd
Requires(postun): systemd

%description
HTTP proxy that caches Go backend responses in Redis.

%prep
# Sources are used directly.

%build
# No compilation is required.

%install
install -D -m 0644 %{SOURCE0} %{buildroot}/usr/libexec/cache-api/cache-api.py

install -D -m 0644 %{SOURCE1} %{buildroot}%{_unitdir}/cache-api.service

install -d -m 0750 %{buildroot}/etc/cache-api

%post
if ! getent group cache-api >/dev/null; then
    groupadd --system cache-api
fi

if ! getent passwd cache-api >/dev/null; then
    useradd --system \
        --gid cache-api \
        --home-dir /nonexistent \
        --no-create-home \
        --shell /sbin/nologin \
        cache-api
fi

chown root:cache-api /etc/cache-api
chmod 0750 /etc/cache-api

%systemd_post cache-api.service

%preun
%systemd_preun cache-api.service

%postun
%systemd_postun_with_restart cache-api.service

%files
%dir /usr/libexec/cache-api
/usr/libexec/cache-api/cache-api.py
%{_unitdir}/cache-api.service
%dir %attr(0750,root,cache-api) /etc/cache-api