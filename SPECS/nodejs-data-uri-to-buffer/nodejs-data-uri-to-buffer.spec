# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-data-uri-to-buffer
Version:        4.0.1
Release:        %autorelease
Summary:        Generate a Buffer instance from a Data URI string
License:        MIT
URL:            https://github.com/TooTallNate/node-data-uri-to-buffer
VCS:            git:https://github.com/TooTallNate/node-data-uri-to-buffer.git
#!RemoteAsset:  sha256:909b782ddcff17ed0aa6d9bdbe77599601f46c8603621c04053e4d42380340e0
Source0:        https://registry.npmjs.org/data-uri-to-buffer/-/data-uri-to-buffer-4.0.1.tgz
Provides:       npm(data-uri-to-buffer) = 4.0.1
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Generate a Buffer instance from a Data URI string

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/data-uri-to-buffer/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/data-uri-to-buffer/package.json

%files
%{_prefix}/lib/node_modules/data-uri-to-buffer

%changelog
%autochangelog
