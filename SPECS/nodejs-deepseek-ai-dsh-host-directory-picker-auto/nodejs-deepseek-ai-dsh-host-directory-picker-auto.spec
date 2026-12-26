# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-host-directory-picker-auto
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Adaptive directory picker: resolves the host situation at boot, mounts the native or browse backend, and advertises that choice to its browser half, which fills ui-workspace's directory flows with the matching surface Factory
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:ad7117f8b2fa78fa50a795747364b8f42835c2f5d8653830e820cf156732c22d
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-host-directory-picker-auto/-/dsh-host-directory-picker-auto-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-host-directory-picker-auto) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/dsh-launch-environment) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-host-webserver) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-launch-environment) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-host-webserver) = 0.3.0-rc.5

%description
Adaptive directory picker: resolves the host situation at boot, mounts the native or browse backend, and advertises that choice to its browser half, which fills ui-workspace's directory flows with the matching surface Factory

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-directory-picker-auto/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-directory-picker-auto/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-host-directory-picker-auto

%changelog
%autochangelog
