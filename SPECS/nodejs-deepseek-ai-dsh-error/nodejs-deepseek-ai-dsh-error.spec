# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-error
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Dependency-free HarnessError base class with a stable machine-routable code for the DeepSeek Harness
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:6d2d06c7a508be4f282fbc5ed7bc1ea6e4618cd8eee46b412edc11f25b55a95d
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-error/-/dsh-error-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-error) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Dependency-free HarnessError base class with a stable machine-routable code for the DeepSeek Harness

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-error/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-error/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-error

%changelog
%autochangelog
