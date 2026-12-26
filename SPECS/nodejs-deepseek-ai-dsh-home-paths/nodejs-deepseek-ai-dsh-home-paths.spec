# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-home-paths
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Shared filesystem path helpers for the DeepSeek Harness
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:bb985fd7d1b243014febf680af2d809f829669b56a250e9f2a6e0f7ac5ccebed
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-home-paths/-/dsh-home-paths-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-home-paths) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Shared filesystem path helpers for the DeepSeek Harness

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-home-paths/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-home-paths/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-home-paths

%changelog
%autochangelog
