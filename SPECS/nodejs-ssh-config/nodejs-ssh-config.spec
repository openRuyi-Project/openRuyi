# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-ssh-config
Version:        5.3.0
Release:        %autorelease
Summary:        SSH config parser and stringifier
License:        MIT
URL:            https://github.com/cyjake/ssh-config
VCS:            git:https://github.com/cyjake/ssh-config.git
#!RemoteAsset:  sha256:6b603914604cc1954e350dc42c3ee61ddca5980c472c2cae26e4cb8e6e3058b3
Source0:        https://registry.npmjs.org/ssh-config/-/ssh-config-5.3.0.tgz
Provides:       npm(ssh-config) = 5.3.0
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
SSH config parser and stringifier

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/ssh-config/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/ssh-config/package.json

%files
%{_prefix}/lib/node_modules/ssh-config

%changelog
%autochangelog
