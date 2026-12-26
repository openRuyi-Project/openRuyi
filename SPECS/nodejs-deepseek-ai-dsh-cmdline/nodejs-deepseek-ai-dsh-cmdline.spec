# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-cmdline
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Immutable command-line handoff from a dsh launcher to any app plugin that injects cmdlineArgs
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:e4150f21ea6c5e8761ae2937a97495b3caeacb61a2bc19251d0d63c15a648239
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-cmdline/-/dsh-cmdline-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-cmdline) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1

%description
Immutable command-line handoff from a dsh launcher to any app plugin that injects cmdlineArgs

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-cmdline/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-cmdline/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-cmdline

%changelog
%autochangelog
